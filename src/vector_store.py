import numpy as np

class VectorStore:
    def __init__(self):
        self.vectors = []
        self.metadata = []


    def add(self, embeddings, meta):
        self.vectors.append(embeddings)
        self.metadata.append(self.metadata)

    
    def cosine_similarity(self, a, b):

        dot = np.dot(a, b)
        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)

        if norm_a == 0 and norm_b == 0:
            return 0
        
        return dot/(norm_a * norm_b)
    
    def search(self, query_embedding, top_k = 3):
        scores = []

        for i, vec in enumerate(self.vectors):
            score = self.cosine_similarity(query_embedding, vec)
            scores.append({
                "score": score,
                'meta': self.metadata[i]
            })

        
        scores = sorted(scores, key=lambda x: x['score'], reverse=True)

        return scores[:top_k]
