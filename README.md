# Gestion de Stages (Python + Tkinter)

Application de bureau en Python (Tkinter) pour gérer les stages : encadrants, entreprises, étudiants et stages.

Résumé

- Interface graphique basée sur Tkinter (fenêtres Toplevel pour chaque entité).
- Persistance via MySQL (mysql-connector-python). Le fichier db.py contient la logique de connexion et crée la base de données `gestion_stages` si nécessaire.

Fonctionnalités

- CRUD pour : Encadrants, Entreprises, Étudiants et Stages.
- Affichage des enregistrements avec ttk.Treeview.
- Comboboxes pour lier étudiants ↔ encadrants et stages ↔ entreprises.

Prérequis

- Python 3.8+ (ou version moderne de CPython)
- MySQL server accessible (ou possibilité de migrer vers SQLite)

Installation

```bash
# cloner le dépôt
git clone https://github.com/Zinebfrindy/python-project.git
cd python-project

# optionnel : créer un environnement virtuel
python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows
# venv\Scripts\activate

# installer les dépendances
pip install -r requirements.txt
```

Configurer la base de données

Le fichier `db.py` utilise par défaut :

- host: localhost
- user: root
- password: 123456
- database: gestion_stages

Avant de lancer l'application, soit créez un utilisateur/une base MySQL correspondante, soit modifiez `db.py` pour utiliser vos identifiants (ou pour utiliser SQLite — option ci‑dessous).

Lancement

```bash
python main.py
```

L'application ouvrira une fenêtre "Gestion de Stages" avec un menu principal permettant d'accéder aux fenêtres Encadrants / Entreprises / Étudiants / Stages.

Tests

Aucun test automatisé inclus. Si vous ajoutez des tests, utilisez pytest et documentez la commande ici.

Migrer vers SQLite (optionnel, pour exécution locale sans MySQL)

Pour faciliter les tests locaux, je peux proposer une version alternative de `db.py` basée sur SQLite (fichier unique `.db`) :

- Avantage : pas d'installation de MySQL, plus simple pour les démonstrations.
- Inconvénient : différent comportement SQL pour certaines requêtes (mais adapté ici).

Nommage du dépôt

Recommandation de nom : `gestion-stages` (petit, clair, en minuscules et avec tirets) — vous pouvez renommer le dépôt depuis les paramètres GitHub (Settings → Repository name).

Contribution

Les contributions sont bienvenues : ouvrez une issue ou une pull request.

Licence

Précisez ici la licence (p.ex. MIT) si vous souhaitez rendre le projet open-source.

Contact

Mainteneur: @Zinebfrindy
