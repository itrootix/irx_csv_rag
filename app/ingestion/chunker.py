"""
Chunker module - implements chunking strategy for text data
"""
from app.ingestion.parser import row_to_text
import pandas as pd

def clean_metadata(row_dict):
    clean = {}
    for k, v in row_dict.items():
        if pd.isna(v):
            clean[k] = None
        else:
            clean[k] = v
    return clean


def create_chunks(df):
    print("✂️ Creating chunks...")

    documents = []

    for idx, row in df.iterrows():
        text = row_to_text(row)

        metadata = clean_metadata(row.to_dict())

        documents.append({
            "id": idx,
            "content": text,
            "metadata": metadata
        })

    print(f"✅ Created {len(documents)} chunks")
    return documents