# rag-system

A simple RAG (Retrieval-Augmented Generation) system built around five fake business documents for a fictional company, **Meridian Outdoor Gear, Inc.**

## The documents

All documents live in `data/docs/` as plain Markdown, so they're easy to read and edit by hand (or by an AI assistant). Each file starts with a `key: value` front matter block for metadata.

| ID | File | Type | What's in it |
|---|---|---|---|
| D001 | `01-q3-2026-quarterly-business-review.md` | Quarterly Business Review | Revenue by channel/category, KPIs, Q4 outlook |
| D002 | `02-travel-and-expense-policy.md` | Employee Handbook Policy | Approvals, hotel caps, per diems, expense deadlines |
| D003 | `03-kestrel-textiles-supply-agreement.md` | Vendor Contract | Fabric pricing, lead times, quality and delivery SLAs |
| D004 | `04-traillite-2-launch-plan.md` | Product Launch Plan | Specs, pricing, channel plan, budget, timeline |
| D005 | `05-reno-wms-outage-postmortem.md` | Incident Postmortem | Timeline, root cause, cost, action items |

The documents reference each other on purpose. For example, the outage in D005 affects the Q3 numbers in D001 and the launch inventory in D004, and the fabric in D003 is what TrailLite 2 is made from. This lets you test questions that need more than one document.

## How it works

```mermaid
flowchart LR
    subgraph startup["At startup (once per launch)"]
        A["data/docs/*.md<br/>5 files"] -->|read| B["parse_markdown_document<br/>front matter → metadata"]
        B -->|body| C["chunk_by_section<br/>split at ## → 54 chunks"]
    end
    C -->|54 section texts| M(["all-MiniLM-L6-v2<br/>text → 384-d vector"])
    M -->|add| I[("faiss.IndexFlatIP<br/>54 vectors")]
    subgraph query["Per question"]
        Q["your question"] -->|encode| M
        I -->|"top_k = 3"| R["top-k chunks<br/>score · doc · section"]
        R --> X["answer_query<br/>joins chunks → context"]
    end
    X -.->|"prompt (not built yet)"| L["LLM"]
```

A fuller version with notes is in `docs/rag-diagram.html`.

1. Each Markdown file is loaded and split into chunks at its `##` section headings.
2. Chunks are embedded with `sentence-transformers/all-MiniLM-L6-v2` and stored in an in-memory FAISS index.
3. A query returns the top-k most similar sections, plus a `context` string ready to pass to an LLM.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python app.py "What was the total cost of the Reno outage?"
python app.py --demo
python app.py --top-k 5 "What is the per diem in Denver?"
```

## Adding documents

Drop a new `.md` file into `data/docs/` with a front matter block like:

```
---
id: D006
title: My New Document
document_type: Memo
---
```

The index is rebuilt each time the app runs.

## Project layout

- `data/docs/`: the knowledge base, as Markdown files.
- `src/rag.py`: loading, chunking, embedding, and retrieval.
- `app.py`: CLI entry point.
