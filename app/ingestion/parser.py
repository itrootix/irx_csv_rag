"""
Parser module - converts CSV rows to text format
"""
import pandas as pd
from app.config import PII_COLUMNS

def row_to_text(row):
    """
    Convert structured row -> meaningful text, excluding PII columns.
    """

    text = []

    for col, val in row.items():
        if col in PII_COLUMNS:
            continue  # skip PII fields
        if pd.notna(val):
            text.append(f"{col}: {val}")

    return " | ".join(text)