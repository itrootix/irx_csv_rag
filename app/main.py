"""
Entry point for the CSV RAG system (CLI or API)
"""
from app.pipeline.ingest_pipeline import run_ingestion
from app.pipeline.rag_pipeline import run_rag


def main():
    print("1. Run Ingestion")
    print("2. Query RAG")

    choice = input("Select option: ")

    if choice == "1":
        run_ingestion()

    elif choice == "2":
        while True:
            query = input("\nAsk (type 'exit'): ")

            if query.lower() == "exit":
                break

            run_rag(query)


if __name__ == "__main__":
    main()