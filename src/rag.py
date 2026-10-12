import re
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


def parse_markdown_document(path):
    """Split a markdown file into (metadata, body) using a simple `key: value` front matter block."""
    text = Path(path).read_text(encoding="utf-8")
    metadata = {}
    body = text
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if match:
        for line in match.group(1).splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                metadata[key.strip()] = value.strip()
        body = match.group(2)
    metadata.setdefault("id", Path(path).stem)
    metadata.setdefault("title", Path(path).stem)
    metadata["source"] = Path(path).name
    return metadata, body.strip()


def chunk_by_section(body):
    """Split a markdown body on `##` headings. Returns a list of (section_title, text)."""
    chunks = []
    section_title = "Introduction"
    lines = []
    for line in body.splitlines():
        if line.startswith("## "):
            if "".join(lines).strip():
                chunks.append((section_title, "\n".join(lines).strip()))
            section_title = line[3:].strip()
            lines = []
        elif line.startswith("# "):
            continue
        else:
            lines.append(line)
    if "".join(lines).strip():
        chunks.append((section_title, "\n".join(lines).strip()))
    return chunks


class SimpleRAG:
    def __init__(self, docs_dir, top_k=3, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        self.docs_dir = Path(docs_dir)
        self.top_k = top_k
        self.model = SentenceTransformer(model_name)
        self.documents = self._load_documents()
        self.chunks = self._build_chunks()
        self.index = self._build_index()

    def _load_documents(self):
        documents = []
        for path in sorted(self.docs_dir.glob("*.md")):
            metadata, body = parse_markdown_document(path)
            documents.append({**metadata, "body": body})
        return documents

    def _build_chunks(self):
        chunks = []
        for doc in self.documents:
            for section, text in chunk_by_section(doc["body"]):
                chunks.append({
                    "document_id": doc["id"],
                    "title": doc["title"],
                    "document_type": doc.get("document_type", ""),
                    "source": doc["source"],
                    "section": section,
                    "text": text,
                })
        return chunks

    def _build_index(self):
        texts = [f"{c['title']} - {c['section']}\n{c['text']}" for c in self.chunks]
        embeddings = self.model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
        embeddings = np.asarray(embeddings, dtype="float32")
        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(embeddings)
        return index

    def retrieve(self, query):
        query_embedding = self.model.encode([query], convert_to_numpy=True, normalize_embeddings=True)
        query_embedding = np.asarray(query_embedding, dtype="float32")

        scores, indices = self.index.search(query_embedding, min(self.top_k, len(self.chunks)))
        results = []
        for score, index in zip(scores[0], indices[0]):
            if index == -1:
                continue
            results.append({"score": float(score), **self.chunks[int(index)]})
        return results

    def answer_query(self, query):
        sources = self.retrieve(query)
        if not sources:
            return {
                "query": query,
                "answer": "No relevant documents were found for that query.",
                "sources": [],
                "context": "",
            }

        context = "\n\n".join(
            f"[{source['document_id']}] {source['title']} > {source['section']}\n{source['text']}"
            for source in sources
        )

        answer = (
            "Most relevant passages: "
            + "; ".join(f"{s['title']} > {s['section']}" for s in sources)
            + ". For a production RAG system, pass the context below to an LLM to produce a final answer."
        )

        return {"query": query, "answer": answer, "sources": sources, "context": context}


if __name__ == "__main__":
    rag = SimpleRAG(Path(__file__).resolve().parent.parent / "data" / "docs", top_k=3)
    print(rag.answer_query("What caused the Reno warehouse outage?")["context"])
