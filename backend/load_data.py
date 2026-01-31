import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_products():
    path = os.path.join(BASE_DIR, "..", "data", "products.csv")
    df = pd.read_csv(path, encoding="latin1")

    if "ï»¿id" in df.columns:
        df.rename(columns={"ï»¿id": "id"}, inplace=True)

    df = df[["name", "brand", "categories", "reviews.text"]].fillna("")
    df["search_text"] = (
        df["name"] + " " +
        df["brand"] + " " +
        df["categories"] + " " +
        df["reviews.text"]
    )

    return df
