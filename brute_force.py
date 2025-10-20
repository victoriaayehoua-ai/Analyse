import time
from itertools import combinations
from actions_data import BUDGET_MAX

def brute_force_solver(actions, budget_max=BUDGET_MAX):
    """
    Résout le problème du sac à dos par exploration exhaustive (Force Brute).
    Complexité: O(N * 2^N).
    """
    start_time = time.time()
    N = len(actions)
    
    best_profit = -1.0
    best_selection = []
    best_cost = 0

    # Itérer sur toutes les tailles de sous-ensembles possibles (de 1 à N)
    for k in range(1, N + 1):
        # Générer toutes les combinaisons de k actions
        for combination in combinations(actions, k):
            current_cost = sum(a.cost for a in combination)
            current_profit = sum(a.profit_value for a in combination)

            # 1. Vérification de la contrainte budgétaire
            if current_cost <= budget_max:
                # 2. Vérification de l'optimalité
                if current_profit > best_profit:
                    best_profit = current_profit
                    best_cost = current_cost
                    best_selection = list(combination)

    end_time = time.time()
    
    return {
        "algo": "Force Brute",
        "selection": best_selection,
        "total_cost": best_cost,
        "total_profit": best_profit,
        "time_ms": (end_time - start_time) * 1000
    }

if __name__ == '__main__':
    # Exemple d'utilisation du module seul
    print("Exécution du module Force Brute...")