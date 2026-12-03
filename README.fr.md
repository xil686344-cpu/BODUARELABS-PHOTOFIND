[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | **🇫🇷 Français** | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind : photo dedans, produit dehors, recherche ecommerce en un clic](docs/screenshot-photofind-fr.png)

![Démo PhotoFind : ouvrez, identifiez, cherchez, historique — pas à pas](docs/demo-photofind-fr.gif)

App macOS **qui trouve des produits sur les sites ecommerce depuis une photo** : la vision IA identifie l'objet (nom, marque, mots-clés), puis recherche en un clic sur Amazon, eBay, AliExpress, Google Shopping et plus. BoduareLabs ©. Fonctionne sur **Catalina (10.15)** et versions suivantes — **Monterey (12)** sur Mac Pro 2013 (Trashcan) inclus. **D'abord hors ligne** : vision locale via Ollama, pas de compte.

*Fenêtre : photo + aperçu, produit identifié, boutons boutiques, historique local (maquette fidèle au code tkinter).*

## Fonctionnalités

- 📷 Photo dedans (PNG/JPG/GIF/WebP) avec aperçu — redimensionnée sur le Mac avec `sips`
- 🧠 Vision IA : modèle local (Ollama + `qwen2.5-vl`/`llava`) ou cloud (Claude, OpenAI-compatible)
- 🛒 Recherche en un clic sur 6 boutiques : Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi — ou « tout ouvrir » d'un coup
- 🕘 Historique local des recherches (JSON dans `lavoro/`, max 200 entrées)
- 🐍 Stdlib Python 3.8 + tkinter uniquement : zéro dépendance, tourne sur Catalina

## Prérequis

- macOS **Catalina (10.15)** ou supérieur (**Monterey (12)** sur Mac Pro 2013 inclus), Python 3.8+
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

Seules des URL publiques de recherche s'ouvrent dans votre navigateur — aucun compte lié, aucun suivi par l'app.

## Confidentialité

La photo n'est envoyée qu'au fournisseur choisi en config (local = reste sur votre Mac). Les boutiques s'ouvrent comme de simples recherches dans le navigateur. Docs internes en italien (voir `docs/VISIONE-LOCALE.md`).

## Monterey sur Mac Pro 2013 (Trashcan) : TIPS et SOLUTIONS

Pensé pour ce Mac : **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6 cœurs, 64 Go de RAM, double AMD FirePro D500 — sous macOS Monterey (12.x)**, le dernier macOS officiel pour cette machine. Catalina reste pris en charge : ci-dessous des notes pour Monterey.

- **Bon Python** : installe Python 3.11/3.12 Intel 64 bits depuis python.org (NI le Python système NI les builds ARM). Test : `python3 -c "import tkinter; print('ok')"`.
- **Lancement** : `python3 photofind.py` depuis le Terminal. Si la fenêtre reste blanche, relance depuis le Terminal pour lire l'erreur.
- **IA locale sur CPU** : les D500 n'accélèrent pas les modèles — tout tourne sur le CPU 6 cœurs. Avec 64 Go garde navigateur + modèle ouverts : modèles 7B (`ollama pull qwen2.5-vl:7b`) ; la première réponse est lente, c'est normal.
- **Autorisations** : au premier lancement, autorise Micro/Accès complet au disque dans Réglages Système → Confidentialité et Sécurité si demandé.
- **WORKAROUND pour `.command`** : GitHub retire le bit exécutable → `chmod +x *.command` avant le double-clic.

## Licence

**MIT © 2026 BoduareLabs** — texte complet dans [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
