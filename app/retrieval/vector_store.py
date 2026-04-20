import psycopg2
from psycopg2.extras import Json
from app.config import DB_CONFIG

def get_connection():
    conn = psycopg2.connect(**DB_CONFIG)
    return conn


def insert_document(conn, doc, embedding):
    """Insert document with pgvector embedding"""
    cur = conn.cursor()
    
    # Insert with pgvector type (embedding is a list of floats)
    cur.execute(
        """
        INSERT INTO documents (content, metadata, embedding)
        VALUES (%s, %s, %s)
        """,
        (doc["content"], Json(doc["metadata"]), embedding)
    )
    
    conn.commit()


def create_index(conn):
    """Create ivfflat index for fast retrieval.
    lists must be <= sqrt(num_rows). For 20 rows, lists=1 is correct.
    """
    cur = conn.cursor()

    cur.execute(
        """
        CREATE INDEX IF NOT EXISTS idx_embedding
        ON documents
        USING ivfflat (embedding vector_cosine_ops)
        WITH (lists = 1);
        """
    )

    conn.commit()