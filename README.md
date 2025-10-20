// ...existing code...
# Analyse décisionnelle — Projet

Résumé
- Petit projet d'analyse décisionnelle appliqué à un jeu de données d'actions (prix et pourcentage de profit).
- Objectif : explorer les données, évaluer opportunités d'investissement et prototype d'algorithmes de sélection (ex : optimisation sous contrainte de budget, tri par rendement).

Données
- Fichier principal : `dataset_test_1.csv`
- Colonnes :
  - `name` : nom de l'action
  - `price` : prix (unité monétaire)
  - `profit_pct` : pourcentage de profit attendu

Structure recommandée du dépôt
- data/ — jeux de données (ex: `dataset_test_1.csv`)
- src/ — scripts Python (ex: `analyze.py`, `models.py`)
- notebooks/ — notebooks Jupyter d'exploration
- output/ — graphiques et résultats exportés
- README.md — ce fichier

Prérequis
- Windows (instructions ci‑dessous pour PowerShell/Invite)
- Python 3.8+
- Packages usuels : pandas, numpy, matplotlib, seaborn, scikit-learn
  - Exemple d'installation :
    - PowerShell :
      - python -m venv .venv
      - .\.venv\Scripts\Activate
      - pip install pandas numpy matplotlib seaborn scikit-learn jupyter

Exemples d'utilisation
- Lancer un notebook d'exploration :
  - jupyter lab
- Script d'analyse (exemple générique) :
  - python src/analyze.py data/dataset_test_1.csv
- Commande rapide pour visualiser le début du CSV :
  - Python interactif :
    - import pandas as pd
    - df = pd.read_csv("data/dataset_test_1.csv")
    - df.head()

Bonnes pratiques
- Versionner le code et ignorer l'environnement virtuel (`.venv`) dans `.gitignore`.
- Documenter les scripts avec des README partiels dans `src/` et `notebooks/`.

Extensions possibles
- Modèle d'optimisation (knapsack) pour sélection sous contrainte de budget.
- Simulation Monte‑Carlo sur le profit attendu.
- Dashboard simple (Streamlit / Dash) pour visualiser et filtrer les actions.

Licence
- Ajouter une licence (MIT/Apache/etc.) selon préférence.

Contact / suite
- Indiquer ici les contributeurs ou la manière de lancer des issues / demandes de fonctionnalités.