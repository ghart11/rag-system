import argparse
from pathlib import Path

from src.rag import SimpleRAG


def print_result(result, show_context):
    print(result["answer"])
    print("\nRelevant passages:")
    for source in result["sources"]:
        print(f"- [{source['document_id']}] {source['title']} > {source['section']} (score={source['score']:.4f})")
    if show_context:
        print("\nContext:\n")
        print(result["context"])


def main():
    parser = argparse.ArgumentParser(description="Simple RAG system over fake business documents")
    parser.add_argument("query", nargs="?", help="A question to ask the system")
    parser.add_argument("--top-k", type=int, default=3, help="Number of passages to retrieve")
    parser.add_argument("--demo", action="store_true", help="Run a few example queries")
    parser.add_argument("--context", action="store_true", help="Print the full retrieved text")
    args = parser.parse_args()

    docs_dir = Path(__file__).resolve().parent / "data" / "docs"
    rag = SimpleRAG(docs_dir, top_k=args.top_k)

    if args.demo:
        demo_queries = [
            "How many PTO days does an employee with 4 years of service get?",
            "Why did Q3 revenue miss plan?",
            "What service credit does Pinecrest owe if WMS uptime is 99.08%?",
            "How much does the Ridgeline 2 tent weigh and cost?",
            "What caused the Labor Day sale outage?",
        ]
        for q in demo_queries:
            print(f"\nQuery: {q}\n")
            print_result(rag.answer_query(q), args.context)
        return

    if not args.query:
        print("Please provide a query, or use --demo to see example searches.")
        return

    print_result(rag.answer_query(args.query), args.context)


if __name__ == "__main__":
    main()
