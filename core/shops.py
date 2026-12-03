# PhotoFind — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""URL di ricerca prodotto sui siti ecommerce (solo query GET pubbliche)."""
import urllib.parse

SHOPS = {
    "google": ("Google Shopping",
               "https://www.google.com/search?tbm=shop&q={q}"),
    "amazon": ("Amazon.it",
               "https://www.amazon.it/s?k={q}"),
    "ebay": ("eBay.it",
             "https://www.ebay.it/sch/i.html?_nkw={q}"),
    "aliexpress": ("AliExpress",
                   "https://www.aliexpress.com/wholesale?SearchText={q}"),
    "idealo": ("idealo.it",
               "https://www.idealo.it/risultati.html?q={q}"),
    "trovaprezzi": ("Trovaprezzi",
                    "https://www.trovaprezzi.it/categoria.aspx?libera={q}"),
    "subito": ("Subito.it",
               "https://www.subito.it/annunci-italia/vendita/usato/?q={q}"),
    "vinted": ("Vinted",
               "https://www.vinted.it/catalog?search_text={q}"),
}


def query_for(info):
    """Query di ricerca da un dict info (marca + nome, fallback keywords)."""
    parts = [p for p in (info.get("marca"), info.get("nome")) if p]
    if parts:
        return " ".join(parts)
    return " ".join((info.get("keywords") or [])[:4])


def url(shop, query):
    """URL completo per uno shop. Solleva KeyError se shop sconosciuto."""
    _, tpl = SHOPS[shop]
    return tpl.format(q=urllib.parse.quote_plus(query))
