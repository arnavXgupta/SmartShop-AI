# backend/products_loader.py
import pandas as pd

def load_products(file_path="../data/products.csv"):
    df = pd.read_csv(file_path)
    return df.to_dict(orient="records")