[🇬🇧 English](README.md) | **🇮🇹 Italiano** | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind: foto dentro, prodotto fuori, ricerca ecommerce one-click](docs/screenshot-photofind-it.png)

App macOS **che trova prodotti sui siti ecommerce da una foto**: la visione AI identifica l'oggetto (nome, marca, parole chiave), poi ricerca one-click su Amazon, eBay, AliExpress, Google Shopping e altri. BoduareLabs ©. Gira su **Catalina (10.15)** in poi. **Prima offline**: visione locale via Ollama, niente account.

*Finestra: foto + anteprima, prodotto identificato, bottoni shop, storico locale (mockup fedele al codice tkinter).*

## Funzioni

- 📷 Foto dentro (PNG/JPG/GIF/WebP) con anteprima — ridimensionata sul Mac con `sips`
- 🧠 Visione AI: modello locale (Ollama + `qwen2.5-vl`/`llava`) o cloud (Claude, OpenAI-compatibile)
- 🛒 Ricerca one-click su 8 shop: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi, Subito.it, Vinted — o "apri tutti" insieme
- ➕ Siti personalizzati: aggiungi i tuoi (es. Gumtree UK, leboncoin Francia) — nome + URL di ricerca con {q} al posto della query, salvati in config.json
- 🕘 Storico ricerche locale (JSON in `lavoro/`, max 200 voci)
- 🐍 Solo stdlib Python 3.8 + tkinter: zero dipendenze, gira su Catalina

## Requisiti

- macOS **Catalina (10.15)** o superiore, Python 3.8+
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
| Subito.it | subito.it |
| Vinted | vinted.it |

Nel browser si aprono solo URL di ricerca pubblici — niente account collegati, niente tracciamento dall'app.

## Siti personalizzati

Bottone **Siti personalizzati…**: scrivi il nome del sito e il suo URL di ricerca, con `{q}` al posto della query. Salvati in `config.json`, i bottoni compaiono insieme agli altri. Esempi:

- Gumtree (UK): `https://www.gumtree.com/search?search_category=all&q={q}`
- leboncoin (Francia): `https://www.leboncoin.fr/recherche?text={q}`

## Privacy

La foto viene inviata solo al gestore scelto in config (locale = resta sul tuo Mac). Gli shop si aprono come semplici ricerche nel browser.

## Licenza

**MIT © 2026 BoduareLabs** — testo completo in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
