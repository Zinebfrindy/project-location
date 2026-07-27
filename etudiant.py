import tkinter as tk
from tkinter import ttk
import db

class EtudiantWindow:
    def __init__(self, parent):
        self.win = tk.Toplevel(parent)
        self.win.title("Étudiants")
        self.id = 0
        self.enc_dict = {}

        fields = [("Nom","e_nom"),("Prénom","e_prenom"),("Email","e_email"),("Téléphone","e_tel")]
        for i, (label, attr) in enumerate(fields):
            tk.Label(self.win, text=label).grid(row=i, column=0)
            setattr(self, attr, tk.Entry(self.win))
            getattr(self, attr).grid(row=i, column=1)

        tk.Label(self.win, text="Encadrant").grid(row=4, column=0)
        self.cb_enc = ttk.Combobox(self.win)
        self.cb_enc.grid(row=4, column=1)

        tk.Button(self.win, text="Ajouter",  command=self.add).grid(row=5, column=0)
        tk.Button(self.win, text="Modifier", command=self.update).grid(row=5, column=1)
        tk.Button(self.win, text="Supprimer",command=self.delete).grid(row=6, column=0)
        tk.Button(self.win, text="Vider",    command=self.clear).grid(row=6, column=1)

        self.tree = ttk.Treeview(self.win, columns=(1,2,3,4,5,6), show="headings")
        for col, h in zip((1,2,3,4,5,6), ["ID","Nom","Prénom","Email","Téléphone","Encadrant"]):
            self.tree.heading(col, text=h)
        self.tree.grid(row=7, column=0, columnspan=2)
        self.tree.bind("<ButtonRelease-1>", self.select)
        self.load_combo(); self.load()

    def load_combo(self):
        for row in db.run("SELECT id_encadrant, nom, prenom FROM encadrant"):
            self.enc_dict[f"{row[1]} {row[2]}"] = row[0]
        self.cb_enc["values"] = list(self.enc_dict.keys())

    def vals(self): return self.e_nom.get(), self.e_prenom.get(), self.e_email.get(), self.e_tel.get()

    def clear(self):
        self.id = 0
        for w in (self.e_nom, self.e_prenom, self.e_email, self.e_tel): w.delete(0, tk.END)
        self.cb_enc.set("")

    def select(self, _):
        data = self.tree.item(self.tree.selection()[0], "values")
        self.clear(); self.id = data[0]
        for w, v in zip((self.e_nom, self.e_prenom, self.e_email, self.e_tel), data[1:]):
            w.insert(0, v)
        if data[5] != "None": self.cb_enc.set(data[5])

    def load(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        sql = "SELECT e.id_etudiant,e.nom,e.prenom,e.email,e.telephone,CONCAT(n.nom,' ',n.prenom) FROM etudiant e LEFT JOIN encadrant n ON e.id_encadrant=n.id_encadrant"
        for row in db.run(sql): self.tree.insert("", "end", values=row)

    def add(self):
        db.run("INSERT INTO etudiant (nom,prenom,email,telephone,id_encadrant) VALUES (%s,%s,%s,%s,%s)", (*self.vals(), self.enc_dict.get(self.cb_enc.get())))
        self.load(); self.clear()

    def update(self):
        if not self.id: return
        db.run("UPDATE etudiant SET nom=%s,prenom=%s,email=%s,telephone=%s,id_encadrant=%s WHERE id_etudiant=%s", (*self.vals(), self.enc_dict.get(self.cb_enc.get()), self.id))
        self.load(); self.clear()

    def delete(self):
        if not self.id: return
        db.run("DELETE FROM etudiant WHERE id_etudiant=%s", (self.id,))
        self.load(); self.clear()
