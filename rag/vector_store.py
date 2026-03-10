import faiss
import numpy as np

class VectorStore:

    def __init__(self, dimension=1536):
        self.index = faiss.IndexFlatL2(dimension)
        self.documents = []

    def add(self, embedding, text):

        vector = np.array([embedding]).astype("float32")

        self.index.add(vector)
        self.documents.append(text)

    def search(self, embedding, k=3):

        vector = np.array([embedding]).astype("float32")

        distances, indices = self.index.search(vector, k)

        results = [self.documents[i] for i in indices[0]]

        return results