import time
from actions_data import BUDGET_MAX

def dynamic_programming_solver(actions, budget_max=BUDGET_MAX):
    """
    Résout le problème du sac à dos 0/1 par Programmation Dynamique.
    Complexité: O(N * W), où W est le budget_max.
    """
    start_time = time.time()
    N = len(actions)
    W = int(budget_max)
    
    # 1. Initialisation de la matrice DP: DP[i][w] = profit max avec i actions et budget w
    # Note: On utilise N+1 et W+1 pour les indexation basées sur 1
    DP = [[0.0 for _ in range(W + 1)] for _ in range(N + 1)]

    # 2. Remplissage de la matrice
    for i in range(1, N + 1):
        action = actions[i-1] # action actuelle (index i-1 dans la liste Python)
        cost_i = action.cost
        profit_i = action.profit_value
        
        for w in range(W + 1):
            if cost_i > w:
                # Trop chère, on ne peut pas la prendre
                DP[i][w] = DP[i-1][w]
            else:
                # max(Ne pas prendre l'action, Prendre l'action)
                profit_if_taken = profit_i + DP[i-1][w - cost_i]
                DP[i][w] = max(DP[i-1][w], profit_if_taken)

    # 3. Retraçage (Backtracking) pour déterminer la sélection des actions
    selected_actions = []
    current_w = W
    for i in range(N, 0, -1):
        # Si la valeur actuelle est différente de la valeur précédente (sans l'action i),
        # c'est que l'action i a été prise.
        if DP[i][current_w] != DP[i-1][current_w]:
            action = actions[i-1]
            selected_actions.append(action)
            current_w -= action.cost

    # 4. Préparer les résultats
    selected_actions.reverse()
    total_cost = sum(a.cost for a in selected_actions)
    total_profit = DP[N][W]
    
    end_time = time.time()
    
    return {
        "algo": "Programmation Dynamique",
        "selection": selected_actions,
        "total_cost": total_cost,
        "total_profit": total_profit,
        "time_ms": (end_time - start_time) * 1000
    }

if __name__ == '__main__':
    # Exemple d'utilisation du module seul
    print("Exécution du module Programmation Dynamique...")