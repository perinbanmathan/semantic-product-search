import faiss
import numpy as np
import pandas as pd

df = pd.read_pickle("data/embedded_products.pkl")

embedding_matrix = np.array(df["embedding"].tolist()).astype("float32")

# Create FAISS index
index = faiss.IndexFlatL2(embedding_matrix.shape[1])
index.add(embedding_matrix)

# Save index
faiss.write_index(index, "data/products.index")

print("FAISS index created")
