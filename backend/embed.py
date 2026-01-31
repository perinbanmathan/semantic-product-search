import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from load_data import load_products

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

print("Loading products...")
df = load_products().sample(5000, random_state=42)

print("Creating embeddings...")
vectorizer = TfidfVectorizer(max_features=6000)
vectors = vectorizer.fit_transform(df["search_text"])

data_dir = os.path.join(BASE_DIR, "..", "data")
pickle.dump(df, open(os.path.join(data_dir, "products.pkl"), "wb"))
pickle.dump(vectors, open(os.path.join(data_dir, "vectors.pkl"), "wb"))
pickle.dump(vectorizer, open(os.path.join(data_dir, "vectorizer.pkl"), "wb"))

print("Embeddings ready")
