import numpy as np

class WeightedPageRank:
    def __init__(self, transition_matrix, damping_factor=0.85, max_iter=100, tol=1e-6):
        self.M = transition_matrix
        self.d = damping_factor
        self.max_iter = max_iter
        self.tol = tol
        self.num_nodes = transition_matrix.shape[0]

    def compute(self):
        # 1. Inicializimi i vektorit të rangimit në mënyrë uniforme
        v = np.ones(self.num_nodes) / self.num_nodes
        
        # 2. Vektori i teleportimit (për shkak të damping factor)
        teleport = np.ones(self.num_nodes) / self.num_nodes
        
        for iteration in range(self.max_iter):
            v_next = self.d * np.dot(self.M, v) + (1 - self.d) * teleport
            
            # Kontrolli i konvergjencës (L1-norm)
            err = np.sum(np.abs(v_next - v))
            if err < self.tol:
                print(f"[PageRank] U arrit konvergjenca në iteracionin e {iteration + 1}.")
                return v_next
                
            v = v_next
            
        print("[Paralajmërim] U arrit numri maksimal i iteracioneve pa konvergjencë të plotë.")
        return v