import pickle
import os
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from llm import explain_match

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

df = pickle.load(open(os.path.join(DATA_DIR, "products.pkl"), "rb"))
vectors = pickle.load(open(os.path.join(DATA_DIR, "vectors.pkl"), "rb"))
vectorizer = pickle.load(open(os.path.join(DATA_DIR, "vectorizer.pkl"), "rb"))

def semantic_search(query, top_k=5):
    query_vec = vectorizer.transform([query])
    scores = cosine_similarity(query_vec, vectors)[0]

    df["score"] = scores
    candidates = df.sort_values("score", ascending=False).head(20)

    results = []
    for _, row in candidates.iterrows():
        product = {
            "name": row["name"],
            "brand": row["brand"]
        }

        results.append({
            "name": row["name"],
            "brand": row["brand"],
            "relevance": round(row["score"] * 100, 2),
            "why_matched": explain_match(query, product)
        })

        if len(results) == top_k:
            break

    return results
