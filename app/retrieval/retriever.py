import json
import math
from app.config import SIMILARITY_THRESHOLD

def retrieve(conn, query_embedding, top_k=5):
    """
    Retrieve similar documents using pgvector cosine distance operator.
    Only returns results within SIMILARITY_THRESHOLD (lower = more similar).
    """
    cur = conn.cursor()

    cur.execute(
        """
        SELECT content, metadata,
               embedding <=> %s::vector AS distance
        FROM documents
        WHERE embedding <=> %s::vector < %s
        ORDER BY distance ASC
        LIMIT %s;
        """,
        (str(query_embedding), str(query_embedding), SIMILARITY_THRESHOLD, top_k)
    )

    results = cur.fetchall()

    print(f"\n📊 Retrieval Results (threshold < {SIMILARITY_THRESHOLD}):")
    if not results:
        print("  ⚠️  No results found within similarity threshold.")
    for r in results:
        if r[2] is not None:
            print(f"  • Distance: {float(r[2]):.4f} | {r[0][:80]}...")

    return results