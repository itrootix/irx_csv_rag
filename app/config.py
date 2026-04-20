"""
Configuration file for database, model names, and system settings
"""
import os

# Database
DB_CONFIG = {
    "host": "localhost",
    "port": 5433,
    "dbname": "rag_db",
    "user": "postgres",
    "password": "ITROOTIX"
}

# Ollama
OLLAMA_BASE_URL = "http://localhost:11434"
LLM_MODEL = "mistral"
EMBED_MODEL = "nomic-embed-text"  # Dedicated embedding model (much better than generative LLMs)

# Data
CSV_PATH = "data/servicenow_incidents_sample.csv"

# Retrieval
TOP_K = 5
SIMILARITY_THRESHOLD = 0.5  # cosine distance: 0=identical, 1=orthogonal; filter above this

# PII - columns to redact from LLM context (still stored in metadata for audit)
PII_COLUMNS = ["Caller", "Assigned To", "Assignment Group"]