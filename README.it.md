[🇬🇧 English](README.md) | **🇮🇹 Italiano** | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind: foto dentro, prodotto fuori, ricerca ecommerce one-click](docs/screenshot-photofind-it.png)

![Demo PhotoFind: apri, identifica, cerca, storico — passo passo](docs/demo-photofind-it.gif)

App macOS **che trova prodotti sui siti ecommerce da una foto**: la visione AI identifica l'oggetto (nome, marca, parole chiave), poi ricerca one-click su Amazon, eBay, AliExpress, Google Shopping e altri. BoduareLabs ©. Gira su **Catalina (10.15)** in poi — **Monterey (12)** su Mac Pro 2013 (Trashcan) incluso. **Prima offline**: visione locale via Ollama, niente account.

*Finestra: foto + anteprima, prodotto identificato, bottoni shop, storico locale (mockup fedele al codice tkinter).*

## Funzioni

- 📷 Foto dentro (PNG/JPG/GIF/WebP) con anteprima — ridimensionata sul Mac con `sips`
- 🧠 Visione AI: modello locale (Ollama + `qwen2.5-vl`/`llava`) o cloud (Claude, OpenAI-compatibile)
- 🛒 Ricerca one-click su 6 shop: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi — o "apri tutti" insieme
- 🕘 Storico ricerche locale (JSON in `lavoro/`, max 200 voci)
- 🐍 Solo stdlib Python 3.8 + tkinter: zero dipendenze, gira su Catalina e Monterey (Mac Pro 2013 incluso)

## Requisiti

- macOS **Catalina (10.15)** o superiore (**Monterey (12)** su Mac Pro 2013 incluso), Python 3.8+
- Un gestore di visione (scegline uno):
  - **Locale (gratis, offline)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5-vl:7b`
  - **Cloud (più preciso)**: chiave API Anthropic o OpenAI-compatibile

## Avvio rapido

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-PhotoFind.git
cd BoduareLabs-PhotoFind
cp config-esempio-ollama.json config.json   # visione locale (niente chiave)
# …oppure: cp config-esempio.json config.json   # cloud (serve PHOTOFIND_LLM_KEY)
python3 photofind.py
```

1. **Apri foto…** e scegli l'immagine del prodotto
2. **Identifica** — il modello restituisce nome, marca, categoria, colore, parole chiave
3. Clicca uno shop (o **Apri tutti gli shop**) — i risultati si aprono nel browser
4. Ogni ricerca finisce nello Storico (`lavoro/storico.json`)

## Gestori

| `provider` in config | Cosa | Chiave | Note |
|---|---|---|---|
| `ollama` | Ollama su 11434 (modello vision) | no | **default**: gratis, offline, lento su CPU Intel |
| `anthropic` | API Claude | sì (`PHOTOFIND_LLM_KEY`) | più preciso, vedi `docs/VISIONE-LOCALE.md` |
| `openai` | API OpenAI | sì (`PHOTOFIND_LLM_KEY`) | qualsiasi modello con visione |
| `custom` | qualsiasi endpoint OpenAI-compatibile (`base_url`) | dipende | es. altri server in rete locale |

Chiave via variabile d'ambiente o portachiavi (una volta):

```bash
security add-generic-password -s photofind-llm -a api-key -w LA-CHIAVE
```

## Shop

| Bottone | Sito |
|---|---|
| Google Shopping | google.com/search?tbm=shop |
| Amazon.it | amazon.it |
| eBay.it | ebay.it |
| AliExpress | aliexpress.com |
| idealo.it | idealo.it |
| Trovaprezzi | trovaprezzi.it |

Nel browser si aprono solo URL di ricerca pubblici — niente account collegati, niente tracciamento dall'app.

## Privacy

La foto viene inviata solo al gestore scelto in config (locale = resta sul tuo Mac). Gli shop si aprono come semplici ricerche nel browser.

## Monterey su Mac Pro 2013 (Trashcan): TIPS e WORKAROUND

Pensato per questo Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6-core, 64 GB di RAM, doppia AMD FirePro D500 — con macOS Monterey (12.x)**, l'ultimo macOS ufficiale per questa macchina. Catalina resta supportata: sotto trovi note aggiuntive per Monterey.

- **Python giusto**: installa Python 3.11/3.12 Intel a 64 bit da python.org (NON il Python di sistema, NON build ARM). Prova: `python3 -c "import tkinter; print('ok')"`.
- **Avvio**: `python3 photofind.py` da Terminale. Se la finestra resta bianca, rilancia da Terminale per leggere l'errore.
- **AI locale su CPU**: le D500 non accelerano i modelli — tutto gira sul 6-core. Con 64 GB tieni aperti browser + modello: usa modelli da 7B (`ollama pull qwen2.5-vl:7b`); la prima risposta è lenta, è normale.
- **Permessi**: al primo avvio consenti Microfono/Accesso completo al disco in Impostazioni di Sistema → Privacy e Sicurezza, se richiesti.
- **WORKAROUND `.command`**: i file da GitHub perdono il permesso di esecuzione → `chmod +x *.command` prima del doppio clic.

## Licenza

**MIT © 2026 BoduareLabs** — testo completo in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
