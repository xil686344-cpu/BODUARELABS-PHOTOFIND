**🇬🇧 English** | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind: photo in, product out, one-click ecommerce search](docs/screenshot-photofind-en.png)

![PhotoFind demo: open, identify, search, history — step by step](docs/demo-photofind-en.gif)

macOS desktop app that **finds products on ecommerce sites from a photo**: AI vision identifies the item (name, brand, keywords), then one-click search on Amazon, eBay, AliExpress, Google Shopping and more. BoduareLabs ©. Runs on **Catalina (10.15)** and later — including **Monterey (12)** on Mac Pro 2013 (Trashcan). **Offline-first**: local vision via Ollama, no account.

*Window: photo + preview, identified product, shop buttons, local history (mockup faithful to the tkinter code).*

## Features

- 📷 Photo in (PNG/JPG/GIF/WebP) with preview — resized on-device with `sips`
- 🧠 AI vision: local model (Ollama + `qwen2.5-vl`/`llava`) or cloud (Claude, OpenAI-compatible)
- 🛒 One-click search on 6 shops: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi — or "open all" at once
- 🕘 Local search history (JSON in `lavoro/`, max 200 entries)
- 🐍 Stdlib Python 3.8 + tkinter only: zero dependencies, runs on Catalina and Monterey (Mac Pro 2013 included)

## Requirements

- macOS **Catalina (10.15)** or later (**Monterey (12)** on Mac Pro 2013 included), Python 3.8+
- Vision provider (pick one):
  - **Local (free, offline)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5-vl:7b`
  - **Cloud (more accurate)**: Anthropic or OpenAI-compatible API key

## Quick start

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-PhotoFind.git
cd BoduareLabs-PhotoFind
cp config-esempio-ollama.json config.json   # local vision (no key)
# …or: cp config-esempio.json config.json   # cloud (needs PHOTOFIND_LLM_KEY)
python3 photofind.py
```

1. **Open photo…** and pick a product picture
2. **Identify** — the model returns name, brand, category, color, keywords
3. Click a shop (or **Open all shops**) — results open in your browser
4. Every search is saved in History (`lavoro/storico.json`)

## Providers

| `provider` in config | What | Key | Notes |
|---|---|---|---|
| `ollama` | Ollama on 11434 (vision model) | no | **default**: free, offline, slow on Intel CPU |
| `anthropic` | Claude API | yes (`PHOTOFIND_LLM_KEY`) | best accuracy, see `docs/VISIONE-LOCALE.md` |
| `openai` | OpenAI API | yes (`PHOTOFIND_LLM_KEY`) | any vision-capable model |
| `custom` | any OpenAI-compatible endpoint (`base_url`) | depends | e.g. other servers on your network |

Key via env var or macOS keychain (one time):

```bash
security add-generic-password -s photofind-llm -a api-key -w THE-KEY
```

## Shops

| Button | Site |
|---|---|
| Google Shopping | google.com/search?tbm=shop |
| Amazon.it | amazon.it |
| eBay.it | ebay.it |
| AliExpress | aliexpress.com |
| idealo.it | idealo.it |
| Trovaprezzi | trovaprezzi.it |

Only public search URLs are opened in your browser — no accounts linked, no tracking by the app.

## Privacy

The photo is sent only to the provider chosen in config (local = stays on your Mac). Shops open as plain searches in your browser. Internal docs are in Italian (see `docs/VISIONE-LOCALE.md`).

## Monterey on Mac Pro 2013 (Trashcan): TIPS and WORKAROUNDS

Written for this Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-core Xeon, 64 GB RAM, dual AMD FirePro D500 — running macOS Monterey (12.x)**, the last official macOS for this machine. Catalina is still supported: below are extra notes for Monterey.

- **Right Python**: install 64-bit Intel Python 3.11/3.12 from python.org (NOT system Python, NOT ARM builds). Test: `python3 -c "import tkinter; print('ok')"`.
- **Launch**: `python3 photofind.py` from Terminal. If the window stays blank, relaunch from Terminal to read the error.
- **Local AI on CPU**: the D500s don't accelerate models — everything runs on the 6-core CPU. With 64 GB keep browser + model open: use 7B models (`ollama pull qwen2.5-vl:7b`); the first answer is slow, that's normal.
- **Permissions**: on first launch allow Microphone/Full Disk Access in System Settings → Privacy & Security if requested.
- **WORKAROUND for `.command` files**: files from GitHub lose the exec bit → `chmod +x *.command` before double-clicking.

## License

**MIT © 2026 BoduareLabs** — full text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>

## Linea base di pensiero — metodo "Ruoli, non contenitori" (2026-12-26)
Vedi `METODO-LINEA-BASE.md` nella root di questa repo (testo completo, 8 fasi).
Attivala con: "applica la linea base" / "brainstorming vero" / "non e' il massimo".
Regola: classifica prima i vincoli (H hard / E engineering / C convenzionale / I ignoto), separa i ruoli dai contenitori, prototipo minimo con soglia scritta prima. Ogni "impossibile" va datato: "impossibile con [strumenti] al [data]".
