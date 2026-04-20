"""
CSV loading module - handles reading CSV files
"""
import pandas as pd

def load_csv(file_path):
    print("📄 Loading CSV...")

    df = pd.read_csv(file_path)
    df = df.astype(object).where(pd.notna(df), None)

    print(f"✅ Loaded {len(df)} rows")
    print(f"🧠 Columns: {list(df.columns)}")

    return df