# Visione locale (100% offline, niente chiave)

PhotoFind identifica il prodotto nella foto con un modello vision.
Due strade: locale (gratis, offline) o cloud (più preciso).

## Locale con Ollama (consigliato)

```bash
ollama pull qwen2.5-vl:7b     # ~4.7 GB, in alternativa llava:7b
cp config-esempio-ollama.json config.json
python3 photofind.py
```

Ollama gira su `127.0.0.1:11434`, PhotoFind lo usa da lì.
Su Mac Intel è lento (CPU): foto piccole e pazienza, oppure passa al cloud.

## Cloud (Claude / OpenAI-compatibile)

```bash
cp config-esempio.json config.json
export PHOTOFIND_LLM_KEY="la-tua-chiave"
python3 photofind.py
```

Oppure salva la chiave nel portachiavi (una volta):

```bash
security add-generic-password -s photofind-llm -a api-key -w LA-CHIAVE
```

## Privacy

La foto viene inviata al provider scelto in config (locale = resta sul Mac).
Gli shop si aprono solo nel browser, con la query di ricerca: nessun account collegato.
