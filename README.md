# rag-system

A simple RAG (Retrieval-Augmented Generation) system built around five fake business documents.

## What this project includes

- Five realistic fake business documents in JSON format
- An in-memory vector index using FAISS + sentence-transformers
- A lightweight retrieval layer for semantic search
- A simple CLI for querying the index

## Quick start

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Run a sample query:

   ```bash
   python app.py "What are the major concerns around cybersecurity at Crestview Capital?"
   ```

3. Or run a few example queries in a loop:

   ```bash
   python app.py --demo
   ```

## Project layout

- `data/documents.json`: fake business documents used as the knowledge base.
- `src/rag.py`: retrieval logic and simple answer synthesis.
- `app.py`: CLI entry point.

## Notes

This is intentionally simple and local-first so it is easy to understand and extend. You can later swap in:

- a database-backed document store
- a different embedding model
- a real LLM for answer generation
- chunking for larger documents
