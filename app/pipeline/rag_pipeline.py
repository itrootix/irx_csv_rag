from app.ingestion.embedder import get_embedding
from app.retrieval.retriever import retrieve
from app.llm.llm import query_llm
from app.retrieval.vector_store import get_connection
from app.config import TOP_K


def run_rag(query):
    conn = get_connection()

    print(f"\n🔍 User Query: {query}")

    query_embedding = get_embedding(query)

    results = retrieve(conn, query_embedding, TOP_K)

    context = "\n\n".join([r[0] for r in results])

    prompt = f"""
You are an assistant for analyzing IT incident data.

Important rules you MUST follow:
- Answer STRICTLY using the context provided below.
- Do NOT reveal any personally identifiable information (PII) such as individual names of callers, reporters, or staff members, email addresses, phone numbers, or team assignments linked to specific individuals.
- If the context does not contain the answer, or is irrelevant, reply exactly: "I am sorry, but the provided documentation does not contain information to answer this question."
- Do not hallucinate or use outside knowledge.

Context:
{context}

Question:
{query}

Answer:"""

    answer = query_llm(prompt)

    print("\n💡 Final Answer:\n")
    print(answer)