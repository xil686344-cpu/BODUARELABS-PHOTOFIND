[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | **🇪🇸 Español** | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind: foto dentro, producto fuera, búsqueda ecommerce en un clic](docs/screenshot-photofind-es.png)

![Demo PhotoFind: abre, identifica, busca, historial — paso a paso](docs/demo-photofind-es.gif)

App macOS **que encuentra productos en sitios ecommerce desde una foto**: la visión AI identifica el objeto (nombre, marca, palabras clave), luego búsqueda en un clic en Amazon, eBay, AliExpress, Google Shopping y más. BoduareLabs ©. Funciona en **Catalina (10.15)** y posteriores — **Monterey (12)** en Mac Pro 2013 (Trashcan) incluido. **Primero sin conexión**: visión local vía Ollama, sin cuenta.

*Ventana: foto + vista previa, producto identificado, botones de tiendas, historial local (maqueta fiel al código tkinter).*

## Funciones

- 📷 Foto dentro (PNG/JPG/GIF/WebP) con vista previa — redimensionada en el Mac con `sips`
- 🧠 Visión AI: modelo local (Ollama + `qwen2.5-vl`/`llava`) o nube (Claude, OpenAI-compatible)
- 🛒 Búsqueda en un clic en 6 tiendas: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi — o "abrir todas" a la vez
- 🕘 Historial local de búsquedas (JSON en `lavoro/`, máx. 200 entradas)
- 🐍 Solo stdlib Python 3.8 + tkinter: cero dependencias, funciona en Catalina y Monterey (Mac Pro 2013 incluido)

## Requisitos

- macOS **Catalina (10.15)** o superior (**Monterey (12)** en Mac Pro 2013 incluido), Python 3.8+
- Un proveedor de visión (elige uno):
  - **Local (gratis, sin conexión)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5-vl:7b`
  - **Nube (más preciso)**: clave API de Anthropic u OpenAI-compatible

## Inicio rápido

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-PhotoFind.git
cd BoduareLabs-PhotoFind
cp config-esempio-ollama.json config.json   # visión local (sin clave)
# …o bien: cp config-esempio.json config.json   # nube (necesita PHOTOFIND_LLM_KEY)
python3 photofind.py
```

1. **Abrir foto…** y elige la imagen del producto
2. **Identificar** — el modelo devuelve nombre, marca, categoría, color, palabras clave
3. Clic en una tienda (o **Abrir todas las tiendas**) — los resultados se abren en el navegador
4. Cada búsqueda queda en el Historial (`lavoro/storico.json`)

## Proveedores

| `provider` en config | Qué | Clave | Notas |
|---|---|---|---|
| `ollama` | Ollama en 11434 (modelo vision) | no | **por defecto**: gratis, sin conexión, lento en CPU Intel |
| `anthropic` | API de Claude | sí (`PHOTOFIND_LLM_KEY`) | más preciso, ver `docs/VISIONE-LOCALE.md` |
| `openai` | API de OpenAI | sí (`PHOTOFIND_LLM_KEY`) | cualquier modelo con visión |
| `custom` | cualquier endpoint OpenAI-compatible (`base_url`) | depende | ej. otros servidores en red local |

Clave por variable de entorno o llavero (una vez):

```bash
security add-generic-password -s photofind-llm -a api-key -w LA-CLAVE
```

## Tiendas

| Botón | Sitio |
|---|---|
| Google Shopping | google.com/search?tbm=shop |
| Amazon.it | amazon.it |
| eBay.it | ebay.it |
| AliExpress | aliexpress.com |
| idealo.it | idealo.it |
| Trovaprezzi | trovaprezzi.it |

En el navegador solo se abren URL públicas de búsqueda — sin cuentas vinculadas, sin rastreo por la app.

## Privacidad

La foto se envía solo al proveedor elegido en config (local = se queda en tu Mac). Las tiendas se abren como simples búsquedas en el navegador. Documentos internos en italiano (ver `docs/VISIONE-LOCALE.md`).

## Monterey en Mac Pro 2013 (Trashcan): TIPS y SOLUCIONES

Pensado para este Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon de 6 núcleos, 64 GB de RAM, doble AMD FirePro D500 — con macOS Monterey (12.x)**, el último macOS oficial para esta máquina. Catalina sigue siendo compatible: abajo hay notas adicionales para Monterey.

- **Python correcto**: instala Python 3.11/3.12 Intel de 64 bits desde python.org (NO el Python del sistema, NO compilaciones ARM). Prueba: `python3 -c "import tkinter; print('ok')"`.
- **Inicio**: `python3 photofind.py` desde la Terminal. Si la ventana queda en blanco, relanza desde la Terminal para leer el error.
- **IA local en CPU**: las D500 no aceleran modelos — todo corre en la CPU de 6 núcleos. Con 64 GB mantén navegador + modelo abiertos: usa modelos 7B (`ollama pull qwen2.5-vl:7b`); la primera respuesta es lenta, es normal.
- **Permisos**: en el primer inicio permite Micrófono/Acceso total al disco en Ajustes del Sistema → Privacidad y Seguridad si se piden.
- **WORKAROUND para `.command`**: los archivos de GitHub pierden el permiso de ejecución → `chmod +x *.command` antes del doble clic.

## Licencia

**MIT © 2026 BoduareLabs** — texto completo en [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
