import sys
import os
import numpy as np

# Sigurohemi që VS Code e gjen dosjen src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ranking.weighted_graph import WeightedGraph
from src.ranking.pagerank import WeightedPageRank
from src.visualization.network_plot import plot_scientific_network
from src.analysis.rank_stability import analyze_damping_effect

def main():
    print("="*60)
    print("PROJEKTI 2: WEIGHTED PAGERANK - HENRI KONDAKCIU (GRUPI 2)")
    print("="*60)
    
    # 1. Ngarkimi i të dhënave
    json_path = os.path.join('examples', 'scientific_network.json')
    graph = WeightedGraph(json_path)
    M = graph.get_transition_matrix()
    
    # 2. Llogaritja e PageRank për d=0.85
    pr_calculator = WeightedPageRank(M, damping_factor=0.85)
    scores = pr_calculator.compute()
    
    # 3. Afishimi i rezultateve të renditura
    print("\n[Rezultatet] Renditja e Artikujve Shkencorë sipas Rëndësisë:")
    ranked_indices = np.argsort(scores)[::-1]
    
    print(f"{'Renditja':<10}{'ID e Artikullit':<20}{'Vlera e PageRank':<20}")
    print("-" * 50)
    for rank, idx in enumerate(ranked_indices):
        node_id = graph.nodes[idx]
        print(f"{rank + 1:<10}{node_id:<20}{scores[idx]:.5f}")
        
    # 4. Analiza e Stabilitetit
    print("\n[Analiza] Po testohet stabiliteti për nivele të ndryshme të damping factor (d)...")
    stability_results = analyze_damping_effect(M)
    print("Top artikulli për d=0.55:", graph.nodes[np.argmax(stability_results[0.5])])
    print("Top artikulli për d=0.85:", graph.nodes[np.argmax(stability_results[0.85])])
    
    # 5. Gjenerimi i Grafikut
    output_fig = os.path.join('results', 'figures', 'rrjeti_citimeve_weighted.png')
    plot_scientific_network(graph, scores, output_fig)
    print("\nSimulimi përfundoi me sukses të plotë!")
    print("="*60)

if __name__ == "__main__":
    main()