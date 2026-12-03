[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | **🇪🇸 Español** | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# PhotoFind

![PhotoFind: foto dentro, producto fuera, búsqueda ecommerce en un clic](docs/screenshot-photofind-es.png)

App macOS **que encuentra productos en sitios ecommerce desde una foto**: la visión AI identifica el objeto (nombre, marca, palabras clave), luego búsqueda en un clic en Amazon, eBay, AliExpress, Google Shopping y más. BoduareLabs ©. Funciona en **Catalina (10.15)** y posteriores. **Primero sin conexión**: visión local vía Ollama, sin cuenta.

*Ventana: foto + vista previa, producto identificado, botones de tiendas, historial local (maqueta fiel al código tkinter).*

## Funciones

- 📷 Foto dentro (PNG/JPG/GIF/WebP) con vista previa — redimensionada en el Mac con `sips`
- 🧠 Visión AI: modelo local (Ollama + `qwen2.5-vl`/`llava`) o nube (Claude, OpenAI-compatible)
- 🛒 Búsqueda en un clic en 8 tiendas: Google Shopping, Amazon.it, eBay.it, AliExpress, idealo.it, Trovaprezzi, Subito.it, Vinted — o "abrir todas" a la vez
- ➕ Sitios personalizados: añade los tuyos (p. ej. Gumtree UK, leboncoin Francia) — nombre + URL de búsqueda con {q} en lugar de la consulta, guardados en config.json
- 🕘 Historial local de búsquedas (JSON en `lavoro/`, máx. 200 entradas)
- 🐍 Solo stdlib Python 3.8 + tkinter: cero dependencias, funciona en Catalina

## Requisitos

- macOS **Catalina (10.15)** o superior, Python 3.8+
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
| Subito.it | subito.it |
| Vinted | vinted.it |

En el navegador solo se abren URL públicas de búsqueda — sin cuentas vinculadas, sin rastreo por la app.

## Sitios personalizados

Botón **Sitios personalizados…**: escribe el nombre del sitio y su URL de búsqueda, con `{q}` en lugar de la consulta. Guardados en `config.json`, los botones aparecen con los demás. Ejemplos:

- Gumtree (UK): `https://www.gumtree.com/search?search_category=all&q={q}`
- leboncoin (Francia): `https://www.leboncoin.fr/recherche?text={q}`

## Privacidad

La foto se envía solo al proveedor elegido en config (local = se queda en tu Mac). Las tiendas se abren como simples búsquedas en el navegador. Documentos internos en italiano (ver `docs/VISIONE-LOCALE.md`).

## Licencia

**MIT © 2026 BoduareLabs** — texto completo en [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
