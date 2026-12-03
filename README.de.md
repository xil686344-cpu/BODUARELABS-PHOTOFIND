[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | **🇩🇪 Deutsch**

# PhotoFind

![PhotoFind: Foto rein, Produkt raus, E-Commerce-Suche per Klick](docs/screenshot-photofind-de.png)

macOS-App, **die Produkte auf E-Commerce-Seiten per Foto findet**: Die KI-Vision erkennt den Artikel (Name, Marke, Schlüsselwörter), dann One-Klick-Suche auf Amazon, eBay, AliExpress, Google Shopping u.v.m. BoduareLabs ©. Läuft ab **Catalina (10.15)**. **Zuerst offline**: lokale Vision via Ollama, kein Konto.

*Fenster: Foto + Vorschau, erkanntes Produkt, Shop-Buttons, lokaler Verlauf (Mockup nah am tkinter-Code).*

## Funktionen

- 📷 Foto rein (PNG/JPG/GIF/WebP) mit Vorschau — auf dem Mac verkleinert mit `sips`
- 🧠 KI-Vision: lokales Modell (Ollama + `qwen2.5-vl`/`llava`) oder Cloud (Claude, OpenAI-kompatibel)
- 🛒 One-Klick-Suche in 8 Shops: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi, Subito.it, Vinted — oder alle auf einmal öffnen
- ➕ Eigene Seiten: füge deine hinzu (z. B. Gumtree UK, leboncoin Frankreich) — Name + Such-URL mit {q} statt der Abfrage, gespeichert in config.json
- 🕘 Lokaler Suchverlauf (JSON in `lavoro/`, max. 200 Einträge)
- 🐍 Nur Stdlib-Python 3.8 + tkinter: null Abhängigkeiten, läuft auf Catalina

## Voraussetzungen

- macOS **Catalina (10.15)** oder neuer, Python 3.8+
- Ein Vision-Anbieter (einen wählen):
  - **Lokal (gratis, offline)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5-vl:7b`
  - **Cloud (präziser)**: Anthropic- oder OpenAI-kompatibler API-Schlüssel

## Schnellstart

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-PhotoFind.git
cd BoduareLabs-PhotoFind
cp config-esempio-ollama.json config.json   # lokale Vision (ohne Schlüssel)
# …oder: cp config-esempio.json config.json   # Cloud (braucht PHOTOFIND_LLM_KEY)
python3 photofind.py
```

1. **Foto öffnen…** und das Produktbild wählen
2. **Erkennen** — das Modell liefert Name, Marke, Kategorie, Farbe, Schlüsselwörter
3. Klick auf einen Shop (oder **Alle Shops öffnen**) — Ergebnisse öffnen im Browser
4. Jede Suche landet im Verlauf (`lavoro/storico.json`)

## Anbieter

| `provider` in config | Was | Schlüssel | Hinweise |
|---|---|---|---|
| `ollama` | Ollama auf 11434 (Vision-Modell) | nein | **Standard**: gratis, offline, langsam auf Intel-CPU |
| `anthropic` | Claude-API | ja (`PHOTOFIND_LLM_KEY`) | präziser, siehe `docs/VISIONE-LOCALE.md` |
| `openai` | OpenAI-API | ja (`PHOTOFIND_LLM_KEY`) | jedes Modell mit Vision |
| `custom` | beliebiger OpenAI-kompatibler Endpoint (`base_url`) | je nach | z.B. andere Server im lokalen Netz |

Schlüssel per Umgebungsvariable oder Schlüsselbund (einmalig):

```bash
security add-generic-password -s photofind-llm -a api-key -w DER-SCHLÜSSEL
```

## Shops

| Button | Seite |
|---|---|
| Google Shopping | google.com/search?tbm=shop |
| Amazon.it | amazon.it |
| eBay.it | ebay.it |
| AliExpress | aliexpress.com |
| idealo.it | idealo.it |
| Trovaprezzi | trovaprezzi.it |
| Subito.it | subito.it |
| Vinted | vinted.it |

Im Browser öffnen sich nur öffentliche Such-URLs — keine verknüpften Konten, kein Tracking durch die App.

## Eigene Seiten

Schaltfläche **Eigene Seiten…**: Name der Seite und ihre Such-URL eingeben, mit `{q}` statt der Abfrage. Gespeichert in `config.json`, die Buttons erscheinen bei den anderen. Beispiele:

- Gumtree (UK): `https://www.gumtree.com/search?search_category=all&q={q}`
- leboncoin (Frankreich): `https://www.leboncoin.fr/recherche?text={q}`

## Datenschutz

Das Foto geht nur an den in config gewählten Anbieter (lokal = bleibt auf deinem Mac). Shops öffnen als einfache Suchen im Browser. Interne Docs auf Italienisch (siehe `docs/VISIONE-LOCALE.md`).

## Lizenz

**MIT © 2026 BoduareLabs** — Volltext in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
