import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

def plot_scientific_network(graph_obj, pagerank_scores, output_path):
    """Gjeneron dhe ruan grafikun e rrjetit të citimeve shkencore."""
    G = nx.DiGraph()
    
    # Shto nyjet
    for node in graph_obj.nodes:
        G.add_node(node)
        
    # Shto lidhjet e peshuara
    for edge in graph_obj.data['edges']:
        G.add_edge(edge['source'], edge['target'], weight=edge['weight'])
        
    plt.figure(figsize=(12, 10))
    pos = nx.spring_layout(G, seed=42) # Pozicionimi i nyjeve
    
    # Madhësia e nyjeve përcaktohet nga vlera e PageRank-ut
    node_sizes = [pagerank_scores[graph_obj.node_to_idx[node]] * 15000 for node in G.nodes()]
    
    # Vizatimi i rrjetit
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color='skyblue', edgecolors='black')
    
    # Vizatimi i lidhjeve (shigjetave) sipas peshës
    edges = G.edges(data=True)
    weights = [edge[2]['weight'] / 2 for edge in edges]
    nx.draw_networkx_edges(G, pos, width=weights, arrowstyle='->', arrowsize=20, edge_color='gray')
    
    # Emrat e artikujve
    nx.draw_networkx_labels(G, pos, font_size=9, font_family='sans-serif', font_weight='bold')
    
    plt.title("Weighted PageRank - Rrjeti i Citimeve Shkencore", fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    
    # Ruajtja e grafikut te dosja results/figures
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"[Grafiku] U ruajt me sukses në: {output_path}")