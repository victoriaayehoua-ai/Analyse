import time
from actions_data import load_actions, BUDGET_MAX
from brute_force import brute_force_solver
from dynamic_prog import dynamic_programming_solver

def format_result(result):
    """Formate les résultats pour l'affichage."""
    print(f"\n--- Résultat {result['algo']} ---")
    print(f"💰 Coût Total: {result['total_cost']:,} F CFA")
    print(f"📈 Profit Total: {result['total_profit']:.2f} F CFA")
    print(f"⏱️ Temps d'exécution: {result['time_ms']:.2f} ms")
    print("-" * 30)
    print(f"Actions ({len(result['selection'])}):")
    for action in result['selection']:
        print(f"  - {action.name} (Coût: {action.cost:,} | Profit: {action.profit_value:.2f})")
    print("-" * 30)

def main():
    """Charge les données et compare les deux solutions."""
    
    # --- 1. Utilisation du Petit Dataset (Validation de la Force Brute) ---
    SMALL_DATA_FILE = 'dataset_test_1.csv'
    print(f"Chargement du petit jeu de données : {SMALL_DATA_FILE}")
    small_actions = load_actions(SMALL_DATA_FILE)
    
    if len(small_actions) > 25:
        print("ATTENTION: Le jeu de données est trop grand pour la Force Brute. Nous testons uniquement la PD sur ce jeu.")
        # Exécuter la PD sur le petit jeu (pour valider)
        result_pd_small = dynamic_programming_solver(small_actions)
        format_result(result_pd_small)
        
    else:
        # Exécuter les deux algorithmes pour comparaison et validation de l'optimalité
        print("Exécution sur le petit jeu pour VALIDER l'optimalité:")
        
        result_brute = brute_force_solver(small_actions)
        result_pd = dynamic_programming_solver(small_actions)
        
        format_result(result_brute)
        format_result(result_pd)

        if abs(result_brute['total_profit'] - result_pd['total_profit']) < 0.01:
            print("\n✅ VALIDATION: Les deux algorithmes ont trouvé le même profit optimal.")
        else:
            print("\n❌ ERREUR: Les profits optimaux ne correspondent pas!")


    print("\n" + "="*50)
    
    # --- 2. Utilisation du Grand Dataset (Test de Performance) ---
    FULL_DATA_FILE = 'dataset_full.csv'
    print(f"Chargement du GRAND jeu de données : {FULL_DATA_FILE}")
    full_actions = load_actions(FULL_DATA_FILE)

    if not full_actions:
        print("Impossible de charger les actions du grand dataset. Veuillez vérifier le fichier.")
        return

    # La Force Brute est trop lente, nous n'exécutons que la PD
    print("Exécution du jeu complet avec la Programmation Dynamique (PD):")
    
    result_pd_full = dynamic_programming_solver(full_actions)
    format_result(result_pd_full)
    
    # Simuler le temps de la force brute pour la comparaison (à titre indicatif)
    brute_force_time_estimate = (2**len(full_actions)) * len(full_actions) * 1e-9 # estimation très grossière
    print(f"\nEstimation du temps Force Brute sur {len(full_actions)} actions: $O({len(full_actions)} \\cdot 2^{len(full_actions)})$.")
    print("La PD est N-A-N-I-E-S-S-A-B-L-E-M-E-N-T plus rapide.")


if __name__ == "__main__":
    main()