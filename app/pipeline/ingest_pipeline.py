"""
Ingest pipeline - orchestrates the data ingestion workflow
"""
from app.ingestion.loader import load_csv
from app.ingestion.chunker import create_chunks
from app.ingestion.embedder import get_embedding
from app.retrieval.vector_store import get_connection, insert_document
from app.config import CSV_PATH


def run_ingestion():
    print("🚀 Starting ingestion pipeline...\n")

    df = load_csv(CSV_PATH)

    documents = create_chunks(df)

    conn = get_connection()
    # Prevent duplicate stacking between test runs
    conn.cursor().execute("TRUNCATE TABLE documents;")
    conn.commit()

    for i, doc in enumerate(documents):
        print(f"\n📦 Processing doc {i+1}/{len(documents)}")

        embedding = get_embedding(doc["content"])

        insert_document(conn, doc, embedding)

    print("\n✅ Ingestion completed!")