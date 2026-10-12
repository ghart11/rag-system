import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class SimpleRAG:
    def __init__(self, documents_path, top_k=3, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        self.documents_path = Path(documents_path)
        self.top_k = top_k
        self.model = SentenceTransformer(model_name)
        self.documents = self._load_documents()
        self.index, self.doc_ids = self._build_index()

    def _load_documents(self):
        with open(self.documents_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _build_index(self):
        texts = [self._document_text(doc) for doc in self.documents]
        embeddings = self.model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
        embeddings = np.asarray(embeddings, dtype="float32")

        dimension = embeddings.shape[1]
        index = faiss.IndexFlatIP(dimension)
        index.add(embeddings)
        doc_ids = [doc["id"] for doc in self.documents]
        return index, doc_ids

    def _document_text(self, doc):
        return f"{doc['title']}\n{doc['company']}\n{doc['document_type']}\n{doc['body']}"

    def retrieve(self, query):
        query_embedding = self.model.encode([query], convert_to_numpy=True, normalize_embeddings=True)
        query_embedding = np.asarray(query_embedding, dtype="float32")

        scores, indices = self.index.search(query_embedding, min(self.top_k, len(self.documents)))
        results = []

        for score, index in zip(scores[0], indices[0]):
            if index == -1:
                continue
            doc = self.documents[int(index)]
            results.append({
                "score": float(score),
                "document_id": doc["id"],
                "title": doc["title"],
                "company": doc["company"],
                "document_type": doc["document_type"],
                "text": doc["body"],
            })

        return results

    def answer_query(self, query):
        sources = self.retrieve(query)
        if not sources:
            return {
                "query": query,
                "answer": "No relevant documents were found for that query.",
                "sources": [],
            }

        context = "\n\n".join(
            f"Document: {source['title']}\nCompany: {source['company']}\n{source['text']}"
            for source in sources
        )

        answer = (
            "Based on the available business documents, the most relevant information is: "
            + " ".join(f"{source['title']} ({source['company']})" for source in sources[:2])
            + ". "
            + "This suggests the answer is grounded in the matching records above. "
            + "For a production RAG system, you would typically pass this context to an LLM to produce a final natural-language answer."
        )

        return {
            "query": query,
            "answer": answer,
            "sources": [{
                "title": source["title"],
                "company": source["company"],
                "score": source["score"],
                "text": source["text"],
            } for source in sources],
            "context": context,
        }


if __name__ == "__main__":
    rag = SimpleRAG("data/documents.json", top_k=3)
    print(rag.answer_query("What cybersecurity issues were raised at Crestview Capital?"))
