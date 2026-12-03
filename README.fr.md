[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | **🇫🇷 Français** | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind : photo dedans, produit dehors, recherche ecommerce en un clic](docs/screenshot-photofind-fr.png)

App macOS **qui trouve des produits sur les sites ecommerce depuis une photo** : la vision IA identifie l'objet (nom, marque, mots-clés), puis recherche en un clic sur Amazon, eBay, AliExpress, Google Shopping et plus. BoduareLabs ©. Fonctionne sur **Catalina (10.15)** et versions suivantes. **D'abord hors ligne** : vision locale via Ollama, pas de compte.

*Fenêtre : photo + aperçu, produit identifié, boutons boutiques, historique local (maquette fidèle au code tkinter).*

## Fonctionnalités

- 📷 Photo dedans (PNG/JPG/GIF/WebP) avec aperçu — redimensionnée sur le Mac avec `sips`
- 🧠 Vision IA : modèle local (Ollama + `qwen2.5-vl`/`llava`) ou cloud (Claude, OpenAI-compatible)
- 🛒 Recherche en un clic sur 8 boutiques : Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi, Subito.it, Vinted — ou « tout ouvrir » d'un coup
- ➕ Sites personnalisés : ajoutez les vôtres (p. ex. Gumtree UK, leboncoin France) — nom + URL de recherche avec {q} à la place de la requête, enregistrés dans config.json
- 🕘 Historique local des recherches (JSON dans `lavoro/`, max 200 entrées)
- 🐍 Stdlib Python 3.8 + tkinter uniquement : zéro dépendance, tourne sur Catalina

## Prérequis

- macOS **Catalina (10.15)** ou supérieur, Python 3.8+
- Un fournisseur de vision (choisissez-en un) :
  - **Local (gratuit, hors ligne)** : [Ollama](https://ollama.com) + `ollama pull qwen2.5-vl:7b`
  - **Cloud (plus précis)** : clé API Anthropic ou OpenAI-compatible

## Démarrage rapide

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-PhotoFind.git
cd BoduareLabs-PhotoFind
cp config-esempio-ollama.json config.json   # vision locale (sans clé)
# …ou : cp config-esempio.json config.json   # cloud (nécessite PHOTOFIND_LLM_KEY)
python3 photofind.py
```

1. **Ouvrir photo…** et choisissez l'image du produit
2. **Identifier** — le modèle renvoie nom, marque, catégorie, couleur, mots-clés
3. Clic sur une boutique (ou **Ouvrir toutes les boutiques**) — les résultats s'ouvrent dans le navigateur
4. Chaque recherche reste dans l'Historique (`lavoro/storico.json`)

## Fournisseurs

| `provider` en config | Quoi | Clé | Notes |
|---|---|---|---|
| `ollama` | Ollama sur 11434 (modèle vision) | non | **par défaut** : gratuit, hors ligne, lent sur CPU Intel |
| `anthropic` | API Claude | oui (`PHOTOFIND_LLM_KEY`) | plus précis, voir `docs/VISIONE-LOCALE.md` |
| `openai` | API OpenAI | oui (`PHOTOFIND_LLM_KEY`) | tout modèle avec vision |
| `custom` | tout endpoint OpenAI-compatible (`base_url`) | dépend | ex. autres serveurs en réseau local |

Clé par variable d'environnement ou trousseau (une fois) :

```bash
security add-generic-password -s photofind-llm -a api-key -w LA-CLÉ
```

## Boutiques

| Bouton | Site |
|---|---|
| Google Shopping | google.com/search?tbm=shop |
| Amazon.it | amazon.it |
| eBay.it | ebay.it |
| AliExpress | aliexpress.com |
| idealo.it | idealo.it |
| Trovaprezzi | trovaprezzi.it |
| Subito.it | subito.it |
| Vinted | vinted.it |

Seules des URL publiques de recherche s'ouvrent dans votre navigateur — aucun compte lié, aucun suivi par l'app.

## Sites personnalisés

Bouton **Sites personnalisés…** : saisissez le nom du site et son URL de recherche, avec `{q}` à la place de la requête. Enregistrés dans `config.json`, les boutons apparaissent avec les autres. Exemples :

- Gumtree (UK) : `https://www.gumtree.com/search?search_category=all&q={q}`
- leboncoin (France) : `https://www.leboncoin.fr/recherche?text={q}`

## Confidentialité

La photo n'est envoyée qu'au fournisseur choisi en config (local = reste sur votre Mac). Les boutiques s'ouvrent comme de simples recherches dans le navigateur. Docs internes en italien (voir `docs/VISIONE-LOCALE.md`).

## Licence

**MIT © 2026 BoduareLabs** — texte complet dans [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
