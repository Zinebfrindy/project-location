import tkinter as tk
import db
from encadrant import EncadrantWindow
from entreprise import EntrepriseWindow
from etudiant import EtudiantWindow
from stage import StageWindow

db.setup()

root = tk.Tk()
root.title("Gestion de Stages")
root.geometry("400x300")

tk.Label(root, text="Menu Principal", font=("Arial", 20)).pack(pady=20)
for text, cls in [("Gérer Encadrants", EncadrantWindow), ("Gérer Entreprises", EntrepriseWindow),
                   ("Gérer Étudiants", EtudiantWindow), ("Gérer Stages", StageWindow)]:
    tk.Button(root, text=text, command=lambda c=cls: c(root), width=20).pack(pady=5)

root.mainloop()
