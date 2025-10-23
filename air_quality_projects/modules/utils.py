import pandas as pd

def save_csv(df, path):
    df.to_csv(path, index=False)
    print(f"💾 Saved CSV: {path}")

def save_json(df, path):
    df.to_json(path, orient="records", indent=2)
    print(f"💾 Saved JSON: {path}")
