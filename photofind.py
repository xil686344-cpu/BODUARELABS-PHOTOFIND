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
    def __init__(self, root, cfg):
        self.root = root
        self.cfg = cfg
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
        self.shop_btns = []
        for s in cfg.get("shops", []):
            if s in shops.SHOPS:
                b = tk.Button(self.shop_frame, text=shops.SHOPS[s][0],
                              command=lambda s=s: self.apri(s),
                              state="disabled", width=14)
                b.pack(side="left", padx=3, pady=3)
                self.shop_btns.append(b)
        tk.Button(dx, text="Apri tutti gli shop",
                  command=self.apri_tutti).pack(anchor="w", pady=4)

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
        for b in self.shop_btns:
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
        for b in self.shop_btns:
            b.config(state="normal")
        self.btn_id.config(state="normal")
        self.stato_var.set("trovato: %s" % shops.query_for(info))
        history.add(self.cfg["workspace"],
                    {"foto": os.path.basename(self.foto or ""),
                     "query": shops.query_for(info),
                     "nome": info.get("nome", "")})
        self.ricarica_storico()

    # -- shop -------------------------------------------------------------
    def apri(self, shop):
        if not self.info:
            return
        webbrowser.open(shops.url(shop, shops.query_for(self.info)))
        self.stato_var.set("aperto %s" % shops.SHOPS[shop][0])

    def apri_tutti(self):
        if not self.info:
            messagebox.showinfo("PhotoFind",
                                "prima identifica un prodotto da una foto")
            return
        for s in self.cfg.get("shops", []):
            if s in shops.SHOPS:
                webbrowser.open(shops.url(s, shops.query_for(self.info)))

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
    App(root, cfg)
    root.mainloop()


if __name__ == "__main__":
    main()
