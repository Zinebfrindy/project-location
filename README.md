# Application de gestion de location de voitures

Ce dépôt contient une application web en Python pour la gestion d'une agence de location de voitures.

## Description

L'application permet :
- la gestion des véhicules (ajout, modification, suppression, consultation),
- la gestion des clients,
- la réservation et le suivi des locations,
- la consultation de l'historique et des disponibilités.

## Technologies

- Python (framework web au choix : Flask / Django)

## Installation

1. Clonez le dépôt :

   git clone https://github.com/Zinebfrindy/python-project.git
   cd python-project

2. Créez un environnement virtuel et installez les dépendances :

   python -m venv venv
   source venv/bin/activate   # on macOS / Linux
   venv\Scripts\activate    # on Windows
   pip install -r requirements.txt

3. Configurez les variables d'environnement (ex. base de données, clé secrète). Voir fichier de configuration ou la section correspondante du code.

4. Lancez l'application :

   flask run   # ou la commande appropriée selon le framework

## Usage

- Accédez à l'application via http://127.0.0.1:5000 (ou le port configuré).
- Créez des véhicules et des clients, puis effectuez des réservations via l'interface.

## Tests

Si des tests sont présents, lancez :

   pytest

## Contribuer

Les contributions sont les bienvenues — ouvrez une issue ou une pull request pour proposer des améliorations.

## License

Précisez la licence du projet si nécessaire (p.ex. MIT). Si aucune licence n'est fournie, le dépôt est privé au propriétaire.

## Contact

Mainteneur: @Zinebfrindy
