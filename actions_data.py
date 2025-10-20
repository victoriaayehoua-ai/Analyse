import csv

# Constante du Problème
BUDGET_MAX = 500000  # 500 000 F CFA

class Action:
    """Représente une action avec son coût et son profit après 2 ans."""
    def __init__(self, name, cost, profit_pct):
        self.name = name
        self.cost = int(cost)
        self.profit_pct = float(profit_pct)
        # Le profit réel est la "valeur" pour notre sac à dos
        self.profit_value = self.cost * (self.profit_pct / 100)
    
    def __repr__(self):
        return f"Action(Name='{self.name}', Cost={self.cost}, Profit={self.profit_value:.2f} F CFA)"

def load_actions(filepath):
    """Charge les actions à partir d'un fichier CSV (format 'name,price,profit_pct')."""
    actions = []
    
    # Détection des entêtes 'price' et 'cost' pour être plus robuste
    try:
        with open(filepath, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                
                # Utiliser 'price' ou 'cost' si l'un ou l'autre est présent
                cost_key = 'price' if 'price' in row else 'cost'
                
                try:
                    cost = int(float(row[cost_key])) # Utiliser float puis int pour gérer les décimaux
                    profit_pct = float(row['profit_pct'])
                    
                    # Filtre de validité (coût positif, action achetable)
                    if cost > 0:
                        action = Action(
                            name=row['name'],
                            cost=cost,
                            profit_pct=profit_pct
                        )
                        actions.append(action)
                except (ValueError, KeyError):
                    # Ignorer les lignes mal formatées ou les actions non pertinentes (coût nul/négatif)
                    continue
                    
    except FileNotFoundError:
        print(f"Erreur : Le fichier {filepath} n'a pas été trouvé.")
    
    return actions