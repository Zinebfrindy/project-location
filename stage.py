import tkinter as tk
from tkinter import ttk
import db

class StageWindow:
    def __init__(self, parent):
        self.win = tk.Toplevel(parent)
        self.win.title("Stages")
        self.id = 0
        self.etu_dict = {}
        self.ent_dict = {}

        fields = [("Titre","e_titre"),("Description","e_desc"),("Date début","e_dd"),("Date fin","e_df")]
        for i, (label, attr) in enumerate(fields):
            tk.Label(self.win, text=label).grid(row=i, column=0)
            setattr(self, attr, tk.Entry(self.win))
            getattr(self, attr).grid(row=i, column=1)

        for i, (label, attr) in enumerate([("Étudiant","cb_etu"),("Entreprise","cb_ent")], start=4):
            tk.Label(self.win, text=label).grid(row=i, column=0)
            setattr(self, attr, ttk.Combobox(self.win))
            getattr(self, attr).grid(row=i, column=1)

        tk.Button(self.win, text="Ajouter",  command=self.add).grid(row=6, column=0)
        tk.Button(self.win, text="Modifier", command=self.update).grid(row=6, column=1)
        tk.Button(self.win, text="Supprimer",command=self.delete).grid(row=7, column=0)
        tk.Button(self.win, text="Vider",    command=self.clear).grid(row=7, column=1)

        self.tree = ttk.Treeview(self.win, columns=(1,2,3,4,5,6), show="headings")
        for col, h in zip((1,2,3,4,5,6), ["ID","Titre","Étudiant","Entreprise","Début","Fin"]):
            self.tree.heading(col, text=h)
        self.tree.grid(row=8, column=0, columnspan=2)
        self.tree.bind("<ButtonRelease-1>", self.select)
        self.load_combos(); self.load()

    def load_combos(self):
        for r in db.run("SELECT id_etudiant,nom,prenom FROM etudiant"):
            self.etu_dict[f"{r[1]} {r[2]}"] = r[0]
        self.cb_etu["values"] = list(self.etu_dict.keys())
        for r in db.run("SELECT id_entreprise,nom FROM entreprise"):
            self.ent_dict[r[1]] = r[0]
        self.cb_ent["values"] = list(self.ent_dict.keys())

    def vals(self):
        return (self.e_titre.get(), self.e_desc.get(),
                self.e_dd.get() or None, self.e_df.get() or None,
                self.etu_dict.get(self.cb_etu.get()), self.ent_dict.get(self.cb_ent.get()))

    def clear(self):
        self.id = 0
        for w in (self.e_titre, self.e_desc, self.e_dd, self.e_df): w.delete(0, tk.END)
        self.cb_etu.set(""); self.cb_ent.set("")

    def select(self, _):
        self.id = self.tree.item(self.tree.selection()[0], "values")[0]
        row = db.run("SELECT titre,description,date_debut,date_fin,id_etudiant,id_entreprise FROM stage WHERE id_stage=%s", (self.id,))[0]
        self.clear(); self.id = self.id
        for w, v in zip((self.e_titre, self.e_desc, self.e_dd, self.e_df), row[:4]):
            w.insert(0, str(v or ""))
        elbl = next((k for k,v in self.etu_dict.items() if v == row[4]), "")
        enlbl = next((k for k,v in self.ent_dict.items() if v == row[5]), "")
        if elbl: self.cb_etu.set(elbl)
        if enlbl: self.cb_ent.set(enlbl)

    def load(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        sql = "SELECT s.id_stage,s.titre,CONCAT(et.nom,' ',et.prenom),en.nom,s.date_debut,s.date_fin FROM stage s LEFT JOIN etudiant et ON s.id_etudiant=et.id_etudiant LEFT JOIN entreprise en ON s.id_entreprise=en.id_entreprise"
        for row in db.run(sql): self.tree.insert("", "end", values=row)

    def add(self):
        db.run("INSERT INTO stage (titre,description,date_debut,date_fin,id_etudiant,id_entreprise) VALUES (%s,%s,%s,%s,%s,%s)", self.vals())
        self.load(); self.clear()

    def update(self):
        if not self.id: return
        db.run("UPDATE stage SET titre=%s,description=%s,date_debut=%s,date_fin=%s,id_etudiant=%s,id_entreprise=%s WHERE id_stage=%s", (*self.vals(), self.id))
        self.load(); self.clear()

    def delete(self):
        if not self.id: return
        db.run("DELETE FROM stage WHERE id_stage=%s", (self.id,))
        self.load(); self.clear()
