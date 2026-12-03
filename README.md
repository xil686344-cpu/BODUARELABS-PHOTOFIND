**🇬🇧 English** | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind: photo in, product out, one-click ecommerce search](docs/screenshot-photofind-en.png)

macOS desktop app that **finds products on ecommerce sites from a photo**: AI vision identifies the item (name, brand, keywords), then one-click search on Amazon, eBay, AliExpress, Google Shopping and more. BoduareLabs ©. Runs on **Catalina (10.15)** and later. **Offline-first**: local vision via Ollama, no account.

*Window: photo + preview, identified product, shop buttons, local history (mockup faithful to the tkinter code).*

## Features

- 📷 Photo in (PNG/JPG/GIF/WebP) with preview — resized on-device with `sips`
- 🧠 AI vision: local model (Ollama + `qwen2.5-vl`/`llava`) or cloud (Claude, OpenAI-compatible)
- 🛒 One-click search on 8 shops: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi, Subito.it, Vinted — or "open all" at once
- ➕ Custom sites: add your own (e.g. Gumtree UK, leboncoin France) — name + search URL with {q} for the query, saved in config.json
- 🕘 Local search history (JSON in `lavoro/`, max 200 entries)
- 🐍 Stdlib Python 3.8 + tkinter only: zero dependencies, runs on Catalina

## Requirements

- macOS **Catalina (10.15)** or later, Python 3.8+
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
| Subito.it | subito.it |
| Vinted | vinted.it |

Only public search URLs are opened in your browser — no accounts linked, no tracking by the app.

## Custom sites

**Custom sites…** button: type the site name and its search URL, with `{q}` where the query goes. Saved in `config.json`, the button appears with the built-ins. Examples:

- Gumtree (UK): `https://www.gumtree.com/search?search_category=all&q={q}`
- leboncoin (France): `https://www.leboncoin.fr/recherche?text={q}`

## Privacy

The photo is sent only to the provider chosen in config (local = stays on your Mac). Shops open as plain searches in your browser. Internal docs are in Italian (see `docs/VISIONE-LOCALE.md`).

## License

**MIT © 2026 BoduareLabs** — full text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
