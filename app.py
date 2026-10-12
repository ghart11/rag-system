import argparse
from pathlib import Path

from src.rag import SimpleRAG


def main():
    parser = argparse.ArgumentParser(description="Simple RAG system over fake business documents")
    parser.add_argument("query", nargs="?", help="A question to ask the system")
    parser.add_argument("--top-k", type=int, default=3, help="Number of results to retrieve")
    parser.add_argument("--demo", action="store_true", help="Run a few example queries")
    args = parser.parse_args()

    docs_dir = Path(__file__).resolve().parent / "data" / "docs"
    rag = SimpleRAG(docs_dir, top_k=args.top_k)

    if args.demo:
        demo_queries = [
            "What caused the Reno warehouse system outage and how much did it cost?",
            "What is the hotel cap for a trip to San Francisco?",
            "What price does Meridian pay Kestrel for TrailLite 2 canopy fabric?",
            "When do TrailLite 2 pre-orders open and what is the MSRP?",
        ]
        for q in demo_queries:
            result = rag.answer_query(q)
            print(f"\nQuery: {q}\n")
            print(result["answer"])
            print("\nRelevant documents:")
            for doc in result["sources"]:
                print(f"- {doc['title']} > {doc['section']} (score={doc['score']:.4f})")
        return

    if not args.query:
        print("Please provide a query, or use --demo to see example searches.")
        return

    result = rag.answer_query(args.query)
    print(result["answer"])
    print("\nRelevant documents:")
    for doc in result["sources"]:
        print(f"- {doc['title']} > {doc['section']} (score={doc['score']:.4f})")


if __name__ == "__main__":
    main()
