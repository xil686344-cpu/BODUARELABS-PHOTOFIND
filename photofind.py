#!/usr/bin/env python3
# PhotoFind — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Cerca prodotti sui siti ecommerce partendo da una foto.

Foto -> visione AI (locale o cloud) -> nome/marca/keywords ->
link di ricerca one-click su Amazon, eBay, AliExpress e altri.
Solo stdlib Python 3.8 + tkinter: gira su Catalina (10.15).

Uso:
  cp config-esempio-ollama.json config.json   # oppure config-esempio.json (cloud)
  python3 photofind.py
"""
import os
import queue
import shutil
import subprocess
import tempfile
import threading
import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox

from core import config, history, shops, vision

TITOLO = "PhotoFind — cerca prodotti da una foto"


class App:
    def __init__(self, root, cfg, cfg_path="config.json"):
        self.root = root
        self.cfg = cfg
        self.cfg_path = cfg_path
        self.foto = None
        self.info = None
        self.coda = queue.Queue()
        root.title(TITOLO)
        root.geometry("760x600")

        alto = tk.Frame(root)
        alto.pack(fill="x", padx=10, pady=8)
        tk.Button(alto, text="Apri foto…", command=self.scegli,
                  width=12).pack(side="left")
        self.percorso_var = tk.StringVar(value="(nessuna foto)")
        tk.Label(alto, textvariable=self.percorso_var,
                 anchor="w").pack(side="left", fill="x", expand=True,
                                   padx=8)
        self.btn_id = tk.Button(alto, text="Identifica", command=self.via,
                                state="disabled", width=12)
        self.btn_id.pack(side="right")

        corpo = tk.Frame(root)
        corpo.pack(fill="both", expand=True, padx=10)
        sx = tk.Frame(corpo, width=300)
        sx.pack(side="left", fill="y", padx=(0, 10))
        sx.pack_propagate(False)
        self.anteprima = tk.Label(sx, text="(anteprima)",
                                  width=38, height=20, relief="sunken")
        self.anteprima.pack(fill="both", expand=True)
        self._img = None

        dx = tk.Frame(corpo)
        dx.pack(side="left", fill="both", expand=True)
        tk.Label(dx, text="Prodotto identificato:",
                 font=("TkDefaultFont", 11, "bold")).pack(anchor="w")
        self.risultato = tk.Text(dx, height=9, wrap="word", state="disabled")
        self.risultato.pack(fill="x", pady=4)
        tk.Label(dx, text="Cerca su:",
                 font=("TkDefaultFont", 11, "bold")).pack(anchor="w",
                                                          pady=(6, 0))
        self.shop_frame = tk.Frame(dx)
        self.shop_frame.pack(fill="x", pady=4)
        self.shop_btns = []  # [(bottone, etichetta, template)]
        self.ricostruisci_shop()
        riga = tk.Frame(dx)
        riga.pack(fill="x", pady=4)
        tk.Button(riga, text="Apri tutti gli shop",
                  command=self.apri_tutti).pack(side="left")
        tk.Button(riga, text="Siti personalizzati…",
                  command=self.siti_custom).pack(side="left", padx=8)

        tk.Label(root, text="Storico:",
                 font=("TkDefaultFont", 11, "bold")).pack(anchor="w",
                                                          padx=10)
        self.storico = tk.Listbox(root, height=5)
        self.storico.pack(fill="x", padx=10, pady=(0, 4))
        self.ricarica_storico()

        self.stato_var = tk.StringVar(
            value="provider: %s · modello: %s"
            % (cfg.get("provider"), cfg.get("model")))
        tk.Label(root, textvariable=self.stato_var, relief="sunken",
                 anchor="w").pack(fill="x", side="bottom")
        root.after(200, self.poll)

    # -- foto -----------------------------------------------------------
    def scegli(self):
        p = filedialog.askopenfilename(
            title="Scegli una foto del prodotto",
            filetypes=[("Immagini", "*.png *.jpg *.jpeg *.gif *.webp"),
                       ("Tutti", "*.*")])
        if not p:
            return
        self.foto = p
        self.info = None
        self.percorso_var.set(os.path.basename(p))
        self.mostra_anteprima(p)
        self.btn_id.config(state="normal")
        for b, _, _ in self.shop_btns:
            b.config(state="disabled")

    def mostra_anteprima(self, path):
        self._img = None
        thumb = None
        if shutil.which("sips"):
            tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
            tmp.close()
            try:
                p = subprocess.run(
                    ["sips", "-Z", "280", "-s", "format", "png",
                     path, "--out", tmp.name],
                    capture_output=True, timeout=60)
                if p.returncode == 0:
                    thumb = tmp.name
            finally:
                pass
        try:
            img = tk.PhotoImage(file=thumb or path)
            self._img = img
            self.anteprima.config(image=img, text="")
        except tk.TclError:
            self.anteprima.config(text="(anteprima non disponibile)",
                                  image="")
        finally:
            if thumb:
                try:
                    os.unlink(thumb)
                except OSError:
                    pass

    # -- identificazione (thread) ----------------------------------------
    def via(self):
        if not self.foto:
            return
        self.btn_id.config(state="disabled")
        self.stato_var.set("identifico il prodotto…")
        t = threading.Thread(target=self.lavora, daemon=True)
        t.start()

    def lavora(self):
        try:
            info, _raw = vision.identify(self.cfg, self.foto)
            self.coda.put(("ok", info))
        except Exception as e:  # noqa: BLE001 - mostrato in UI
            self.coda.put(("err", str(e)))

    def poll(self):
        try:
            while True:
                kind, payload = self.coda.get_nowait()
                if kind == "ok":
                    self.mostra(payload)
                else:
                    messagebox.showerror("Errore", payload)
                    self.stato_var.set("errore: %s" % payload)
                    self.btn_id.config(state="normal")
        except queue.Empty:
            pass
        self.root.after(200, self.poll)

    def mostra(self, info):
        self.info = info
        righe = ["Nome: %s" % info.get("nome", "?"),
                 "Marca: %s" % (info.get("marca") or "?"),
                 "Categoria: %s" % info.get("categoria", ""),
                 "Colore: %s" % info.get("colore", ""),
                 "Ricerca: %s" % shops.query_for(info),
                 "Parole chiave: %s" % ", ".join(info.get("keywords", []))]
        self.risultato.config(state="normal")
        self.risultato.delete("1.0", "end")
        self.risultato.insert("end", "\n".join(righe))
        self.risultato.config(state="disabled")
        for b, _, _ in self.shop_btns:
            b.config(state="normal")
        self.btn_id.config(state="normal")
        self.stato_var.set("trovato: %s" % shops.query_for(info))
        history.add(self.cfg["workspace"],
                    {"foto": os.path.basename(self.foto or ""),
                     "query": shops.query_for(info),
                     "nome": info.get("nome", "")})
        self.ricarica_storico()

    # -- shop -------------------------------------------------------------
    def apri(self, tpl, etichetta):
        if not self.info:
            return
        webbrowser.open(shops.url_tpl(tpl, shops.query_for(self.info)))
        self.stato_var.set("aperto %s" % etichetta)

    def apri_tutti(self):
        if not self.info:
            messagebox.showinfo("PhotoFind",
                                "prima identifica un prodotto da una foto")
            return
        for _, _, tpl in shops.all_buttons(self.cfg):
            webbrowser.open(shops.url_tpl(tpl, shops.query_for(self.info)))

    def ricostruisci_shop(self):
        for w in self.shop_frame.winfo_children():
            w.destroy()
        self.shop_btns = []
        for _, etichetta, tpl in shops.all_buttons(self.cfg):
            b = tk.Button(self.shop_frame, text=etichetta,
                          command=lambda t=tpl, e=etichetta: self.apri(t, e),
                          state="normal" if self.info else "disabled",
                          width=14)
            b.pack(side="left", padx=3, pady=3)
            self.shop_btns.append((b, etichetta, tpl))

    def siti_custom(self):
        win = tk.Toplevel(self.root)
        win.title("Siti personalizzati")
        win.geometry("560x400")
        tk.Label(win, text="Nome sito:").pack(anchor="w", padx=10,
                                              pady=(8, 0))
        e_nome = tk.Entry(win)
        e_nome.pack(fill="x", padx=10)
        tk.Label(win, text="URL di ricerca ({q} = la query):").pack(
            anchor="w", padx=10, pady=(8, 0))
        e_url = tk.Entry(win)
        e_url.pack(fill="x", padx=10)
        e_url.insert(0, "https://www.esempio.com/cerca?q={q}")
        tk.Label(win, wraplength=540, justify="left", fg="gray",
                 text="Esempi: Gumtree (UK) "
                 "https://www.gumtree.com/search?search_category=all&q={q} "
                 "· leboncoin (FR) "
                 "https://www.leboncoin.fr/recherche?text={q}").pack(
                     fill="x", padx=10, pady=(4, 0))
        lista = tk.Listbox(win)
        lista.pack(fill="both", expand=True, padx=10, pady=8)

        def refresh():
            lista.delete(0, "end")
            for c in self.cfg.get("custom_shops", []):
                lista.insert("end", "%s → %s" % (c.get("name"),
                                                 c.get("url")))

        def salva():
            config.save(self.cfg_path, self.cfg)
            refresh()
            self.ricostruisci_shop()

        def aggiungi():
            nome = e_nome.get().strip()
            url = e_url.get().strip()
            if (not nome or "{q}" not in url
                    or not url.startswith(("http://", "https://"))):
                messagebox.showwarning(
                    "PhotoFind",
                    "servono nome + URL http(s) con {q} al posto della query")
                return
            self.cfg.setdefault("custom_shops", []).append(
                {"name": nome, "url": url})
            salva()
            e_nome.delete(0, "end")
            e_url.delete(0, "end")

        def elimina():
            sel = lista.curselection()
            if not sel:
                return
            del self.cfg.get("custom_shops", [])[sel[0]]
            salva()

        fr = tk.Frame(win)
        fr.pack(fill="x", padx=10, pady=(0, 10))
        tk.Button(fr, text="Aggiungi", command=aggiungi).pack(side="left")
        tk.Button(fr, text="Elimina", command=elimina).pack(side="left",
                                                            padx=8)
        tk.Button(fr, text="Chiudi",
                  command=win.destroy).pack(side="right")
        refresh()

    def ricarica_storico(self):
        self.storico.delete(0, "end")
        for h in history.load(self.cfg["workspace"]):
            self.storico.insert("end", "%s — %s" % (h.get("quando", "?"),
                                                    h.get("query", "?")))


def main():
    qui = os.path.dirname(os.path.abspath(__file__))
    os.chdir(qui)
    cfg = config.load("config.json" if os.path.exists("config.json")
                      else "config-esempio-ollama.json")
    cfg["_llm_key"] = config.llm_key(cfg)
    root = tk.Tk()
    App(root, cfg, "config.json")
    root.mainloop()


if __name__ == "__main__":
    main()
