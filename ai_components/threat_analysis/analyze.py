import numpy as np

def calculate_cpir(infected_ai_nodes, total_ai_nodes, infected_bc_nodes, total_bc_nodes):
    ai_rate = (infected_ai_nodes / total_ai_nodes) * 100 if total_ai_nodes> 0 else 0
    bc_rate = (infected_bc_nodes / total_bc_nodes) * 100 if total_bc_nodes> 0 else 0
    return (ai_rate + bc_rate) /2 #Average cross-platform infection rate

#Example
cpir = calculate_cpir(15, 100, 20, 50)
print(f"CPIR: {cpir: .2f}%")

def adversarial_load_test(srat_count, resilience_threshold=0.8):
    simulated_resilience = np.random.uniform(0, 1, srat_count).mean()
    return simulated_resilience >= resilience_threshold

if adversarial_load_test(50):
    print("Framework resilient to ALT.")