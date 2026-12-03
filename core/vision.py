# PhotoFind — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Identificazione prodotto da foto via stdlib (urllib + sips di macOS).

Gestori locali prima (Ollama con modello vision), poi cloud:
solo Anthropic ha API propria, gli altri parlano OpenAI-compatibile.
"""
import base64
import json
import os
import shutil
import subprocess
import tempfile
import urllib.request

PROVIDERS = {
    # locale: 100% sul tuo Mac, niente chiave
    "ollama": {"kind": "ollama", "url": "http://127.0.0.1:11434/api/chat",
               "timeout": 600},
    # esterni: servono chiave + rete
    "anthropic": {"kind": "anthropic",
                  "url": "https://api.anthropic.com/v1/messages",
                  "timeout": 180},
    "openai": {"kind": "openai",
               "url": "https://api.openai.com/v1/chat/completions",
               "timeout": 180},
    "custom": {"kind": "openai", "url": None, "timeout": 180},
}

PROMPT = (
    "Osserva la foto e identifica il prodotto in vendita ritratto. "
    "Rispondi SOLO con un oggetto JSON valido, senza testo attorno, "
    "con queste chiavi: "
    '{"nome": "nome commerciale del prodotto", '
    '"marca": "marca o produttore, o null se ignota", '
    '"categoria": "categoria (es. cuffie bluetooth, sneaker running, lampada)", '
    '"colore": "colore principale", '
    '"keywords": ["3-6 termini di ricerca per ecommerce, in italiano e inglese"]}.'
)


def _post(url, body, headers, timeout=180):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def prepare_image(path, max_px=1024):
    """Riduce con sips (macOS) e ritorna (base64, media_type).

    Solleva RuntimeError se il file non si legge.
    """
    if not os.path.exists(path):
        raise RuntimeError("foto non trovata: %s" % path)
    data, media = None, "image/jpeg"
    sips = shutil.which("sips")
    if sips:
        tmp = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
        tmp.close()
        try:
            p = subprocess.run(
                [sips, "-Z", str(max_px), "-s", "format", "jpeg",
                 path, "--out", tmp.name],
                capture_output=True, text=True, timeout=60)
            if p.returncode == 0:
                with open(tmp.name, "rb") as f:
                    data = f.read()
        finally:
            try:
                os.unlink(tmp.name)
            except OSError:
                pass
    if data is None:  # niente sips: manda l'originale se PNG/GIF/JPEG
        ext = os.path.splitext(path)[1].lower()
        media = {".png": "image/png", ".gif": "image/gif"}.get(ext,
                                                               "image/jpeg")
        with open(path, "rb") as f:
            data = f.read()
    return base64.b64encode(data).decode("ascii"), media


def parse_info(text):
    """Estrae il primo oggetto JSON dal testo. Solleva ValueError."""
    i = text.find("{")
    if i < 0:
        raise ValueError("il modello non ha risposto in JSON")
    obj, _ = json.JSONDecoder().raw_decode(text[i:])
    if not isinstance(obj, dict) or "nome" not in obj:
        raise ValueError("JSON senza campo 'nome'")
    obj.setdefault("marca", None)
    obj.setdefault("categoria", "")
    obj.setdefault("colore", "")
    kws = obj.get("keywords") or []
    obj["keywords"] = [str(k) for k in kws][:8]
    return obj


def _anthropic(base, key, model, b64, media, max_tokens, timeout):
    j = _post(base,
              {"model": model, "max_tokens": max_tokens,
               "messages": [{"role": "user", "content": [
                   {"type": "image",
                    "source": {"type": "base64",
                               "media_type": media, "data": b64}},
                   {"type": "text", "text": PROMPT}]}]},
              {"x-api-key": key, "anthropic-version": "2023-06-01"},
              timeout=timeout)
    return "".join(b.get("text", "") for b in j.get("content", [])
                   if b.get("type") == "text")


def _openai(base, key, model, b64, media, max_tokens, timeout):
    j = _post(base.rstrip("/") + "/chat/completions",
              {"model": model, "max_tokens": max_tokens,
               "temperature": 0.1,
               "messages": [{"role": "user", "content": [
                   {"type": "text", "text": PROMPT},
                   {"type": "image_url",
                    "image_url": {"url": "data:%s;base64,%s"
                                         % (media, b64)}}]}]},
              {"Authorization": "Bearer " + key}, timeout=timeout)
    ch = (j.get("choices") or [{}])[0].get("message", {})
    return ch.get("content", "")


def _ollama(base, model, b64, max_tokens, timeout):
    j = _post(base,
              {"model": model, "stream": False,
               "options": {"num_predict": max_tokens, "temperature": 0.1},
               "messages": [{"role": "user", "content": PROMPT,
                              "images": [b64]}]},
              {}, timeout=timeout)
    return (j.get("message") or {}).get("content", "")


def identify(cfg, image_path):
    """Ritorna (info_dict, raw_text). Solleva RuntimeError/ValueError."""
    provider = cfg.get("provider", "ollama")
    if provider not in PROVIDERS:
        raise ValueError("provider sconosciuto: %s (usa: %s)"
                         % (provider, ", ".join(PROVIDERS)))
    m = PROVIDERS[provider]
    base = m["url"] or cfg.get("base_url", "")
    if not base:
        raise RuntimeError("provider custom senza base_url in config")
    b64, media = prepare_image(image_path, cfg.get("foto_max_px", 1024))
    if m["kind"] == "ollama":
        raw = _ollama(base, cfg["model"], b64,
                      cfg["max_tokens_risposta"], m["timeout"])
    else:
        key = cfg.get("_llm_key", "")
        if not key:
            raise RuntimeError("manca PHOTOFIND_LLM_KEY per il provider %s"
                               % provider)
        if m["kind"] == "anthropic":
            raw = _anthropic(base, key, cfg["model"], b64, media,
                             cfg["max_tokens_risposta"], m["timeout"])
        else:
            raw = _openai(base, key, cfg["model"], b64, media,
                          cfg["max_tokens_risposta"], m["timeout"])
    return parse_info(raw), raw
