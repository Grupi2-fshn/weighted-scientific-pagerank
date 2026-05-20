import numpy as np
from src.ranking.pagerank import WeightedPageRank

def analyze_damping_effect(transition_matrix, damping_levels=[0.5, 0.75, 0.85, 0.95]):
    """Krahason se si ndryshon renditja e artikujve për nivele të ndryshme të d."""
    results = {}
    for d in damping_levels:
        pr = WeightedPageRank(transition_matrix, damping_factor=d)
        results[d] = pr.compute()
    return results