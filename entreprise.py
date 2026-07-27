import tkinter as tk
from tkinter import ttk
import db

class EntrepriseWindow:
    def __init__(self, parent):
        self.win = tk.Toplevel(parent)
        self.win.title("Entreprises")
        self.id = 0

        fields = [("Nom", "e_nom"), ("Adresse", "e_adr"), ("Téléphone", "e_tel"), ("Email", "e_email")]
        for i, (label, attr) in enumerate(fields):
            tk.Label(self.win, text=label).grid(row=i, column=0)
            setattr(self, attr, tk.Entry(self.win))
            getattr(self, attr).grid(row=i, column=1)

        tk.Button(self.win, text="Ajouter",  command=self.add).grid(row=4, column=0)
        tk.Button(self.win, text="Modifier", command=self.update).grid(row=4, column=1)
        tk.Button(self.win, text="Supprimer",command=self.delete).grid(row=5, column=0)
        tk.Button(self.win, text="Vider",    command=self.clear).grid(row=5, column=1)

        self.tree = ttk.Treeview(self.win, columns=(1,2,3,4,5), show="headings")
        for col, h in zip((1,2,3,4,5), ["ID","Nom","Adresse","Téléphone","Email"]):
            self.tree.heading(col, text=h)
        self.tree.grid(row=6, column=0, columnspan=2)
        self.tree.bind("<ButtonRelease-1>", self.select)
        self.load()

    def vals(self): return self.e_nom.get(), self.e_adr.get(), self.e_tel.get(), self.e_email.get()

    def clear(self):
        self.id = 0
        for w in (self.e_nom, self.e_adr, self.e_tel, self.e_email): w.delete(0, tk.END)

    def select(self, _):
        data = self.tree.item(self.tree.selection()[0], "values")
        self.clear(); self.id = data[0]
        for w, v in zip((self.e_nom, self.e_adr, self.e_tel, self.e_email), data[1:]):
            w.insert(0, v)

    def load(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for row in db.run("SELECT * FROM entreprise"): self.tree.insert("", "end", values=row)

    def add(self):
        db.run("INSERT INTO entreprise (nom,adresse,telephone,email) VALUES (%s,%s,%s,%s)", self.vals())
        self.load(); self.clear()

    def update(self):
        if not self.id: return
        db.run("UPDATE entreprise SET nom=%s,adresse=%s,telephone=%s,email=%s WHERE id_entreprise=%s", (*self.vals(), self.id))
        self.load(); self.clear()

    def delete(self):
        if not self.id: return
        db.run("DELETE FROM entreprise WHERE id_entreprise=%s", (self.id,))
        self.load(); self.clear()
