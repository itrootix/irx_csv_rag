#!/usr/bin/env python
"""
Setup pgvector database for CSV RAG system
Requires: Docker pgvector container running on localhost:5432
"""
import sys
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from app.config import DB_CONFIG

# PostgreSQL connection parameters
DB_USER = DB_CONFIG.get("user", "postgres")
DB_HOST = DB_CONFIG.get("host", "localhost")
DB_PORT = DB_CONFIG.get("port", 5433)
DB_PASSWORD = DB_CONFIG.get("password", "postgres")
DB_NAME_NEW = DB_CONFIG.get("dbname", "rag_db")
DB_NAME_DEFAULT = "postgres"

print("🔧 CSV RAG System - pgvector Setup")
print("=" * 60)

# Step 1: Connect to default database
print("\n1️⃣  Connecting to PostgreSQL...")
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME_DEFAULT
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = conn.cursor()
    print("✅ Connected to PostgreSQL")
except psycopg2.OperationalError as e:
    print(f"❌ Connection failed: {e}")
    print("🚨 Make sure pgvector Docker container is running:")
    print("   docker run --name pgvector-rag -e POSTGRES_PASSWORD=postgres -p 5433:5432 pgvector/pgvector:latest")
    sys.exit(1)

# Step 2: Drop and recreate database
print(f"\n2️⃣  Setting up database '{DB_NAME_NEW}'...")
try:
    # Drop existing database if it exists
    cursor.execute(f"""
        SELECT pg_terminate_backend(pg_stat_activity.pid)
        FROM pg_stat_activity
        WHERE pg_stat_activity.datname = '{DB_NAME_NEW}'
        AND pid <> pg_backend_pid();
    """)
    cursor.execute(f"DROP DATABASE IF EXISTS {DB_NAME_NEW}")
    
    # Create new database using template1 (which has pgvector extension)
    cursor.execute(f"CREATE DATABASE {DB_NAME_NEW} TEMPLATE template1")
    print(f"✅ Database '{DB_NAME_NEW}' created")
except Exception as e:
    print(f"❌ Database setup failed: {e}")
    sys.exit(1)

cursor.close()
conn.close()

# Step 3: Create schema with pgvector
print(f"\n3️⃣  Creating pgvector schema...")
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME_NEW
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = conn.cursor()
    
    # Check if extension exists
    cursor.execute("SELECT COUNT(*) FROM pg_extension WHERE extname = 'vector'")
    ext_exists = cursor.fetchone()[0] > 0
    
    if not ext_exists:
        try:
            cursor.execute("CREATE EXTENSION IF NOT EXISTS vector")
            print("✅ pgvector extension created")
        except Exception as ext_err:
            print(f"⚠️  Extension creation attempted: {ext_err}")
            print("    (Extension may already be inherited from template1)")
    else:
        print("✅ pgvector extension already exists")
    
    # Create documents table (768 dims = nomic-embed-text)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id SERIAL PRIMARY KEY,
            content TEXT NOT NULL,
            metadata JSONB,
            embedding vector(768),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    print("✅ documents table created (768-dim for nomic-embed-text)")

    # Create metadata index
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_documents_metadata
        ON documents USING GIN (metadata)
    """)
    print("✅ Metadata index created")

    # Create ivfflat vector index (lists=1 for small datasets <= ~100 rows)
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_embedding
        ON documents
        USING ivfflat (embedding vector_cosine_ops)
        WITH (lists = 1);
    """)
    print("✅ ivfflat vector index created (lists=1)")

    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Schema creation failed: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ pgvector setup complete!")
print("\nNow run:")
print("  python -m app.main")
print("=" * 60)
