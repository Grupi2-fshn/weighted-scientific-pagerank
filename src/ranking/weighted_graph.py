import json
import numpy as np

class WeightedGraph:
    def __init__(self, json_path):
        with open(json_path, 'r') as f:
            self.data = json.load(f)
        
        self.nodes = [node['id'] for node in self.data['nodes']]
        self.node_to_idx = {node: i for i, node in enumerate(self.nodes)}
        self.num_nodes = len(self.nodes)
        self.matrix = np.zeros((self.num_nodes, self.num_nodes))
        self._build_adjacency_matrix()

    def _build_adjacency_matrix(self):
        for edge in self.data['edges']:
            src = edge['source']
            tgt = edge['target']
            weight = edge['weight']
            if src in self.node_to_idx and tgt in self.node_to_idx:
                i = self.node_to_idx[src]
                j = self.node_to_idx[tgt]
                self.matrix[j, i] = weight # j kthehet ne rresht (kush citon ke)

    def get_transition_matrix(self):
        # Normalizimi i kolonave sipas peshave që shuma të dalë 1
        M = np.zeros_like(self.matrix)
        for i in range(self.num_nodes):
            col_sum = np.sum(self.matrix[:, i])
            if col_sum > 0:
                M[:, i] = self.matrix[:, i] / col_sum
            else:
                # Nyje që nuk citon asgjë (Dangling node) -> shpërndaje uniformisht
                M[:, i] = 1.0 / self.num_nodes
        return M