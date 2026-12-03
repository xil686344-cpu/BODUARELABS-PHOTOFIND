# PhotoFind — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Configurazione: file JSON + variabili d'ambiente + portachiavi macOS."""
import json
import os
import subprocess

DEFAULTS = {
    "provider": "ollama",  # ollama | anthropic | openai | custom
    "base_url": "http://127.0.0.1:11434/v1",  # usato solo da custom
    "model": "qwen2.5-vl:7b",  # modello vision (locale o cloud)
    "max_tokens_risposta": 800,
    "foto_max_px": 1024,  # ridimensiona con sips prima dell'invio
    "shops": ["google", "amazon", "ebay", "aliexpress", "idealo", "trovaprezzi", "subito", "vinted"],
    "custom_shops": [],  # [{"name": "Gumtree (UK)", "url": "https://...?q={q}"}]
    "workspace": "./lavoro",
}


def load(path):
    cfg = dict(DEFAULTS)
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            cfg.update(json.load(f))
    ws = os.path.abspath(cfg["workspace"])
    os.makedirs(ws, exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    cfg["workspace"] = ws
    return cfg


def save(path, cfg):
    """Salva la config su JSON (esclude le chiavi private con prefisso _)."""
    pub = {k: v for k, v in cfg.items() if not k.startswith("_")}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(pub, f, indent=2, ensure_ascii=False)
        f.write("\n")


def _keychain(service, account):
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-s", service,
             "-a", account, "-w"],
            capture_output=True, text=True, timeout=10)
        if out.returncode == 0:
            return out.stdout.strip()
    except Exception:
        pass
    return None


def llm_key(cfg):
    return (os.environ.get("PHOTOFIND_LLM_KEY")
            or _keychain("photofind-llm", "api-key"))
