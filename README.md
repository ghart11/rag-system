# rag-system

A simple RAG (Retrieval-Augmented Generation) system built around five fake business documents from one fictional company, **Halcyon Outdoor Co.**, an outdoor gear brand based in Boulder, Colorado.

## The documents

All documents live in `data/docs/` as plain Markdown, so a person or Claude can read and edit them directly. Each file starts with YAML-style front matter (id, title, type, owner, dates) followed by `##` sections.

| File | ID | Type | What it covers |
|---|---|---|---|
| `01-employee-handbook.md` | HAL-HR-001 | Employee Handbook | Hybrid work, PTO, holidays, parental leave, expenses, gear discount, security, reviews, ethics |
| `02-q3-2026-business-review.md` | HAL-FIN-014 | Quarterly Business Review | Q3 revenue and margin, vendor performance, Ridgeline 2 preorders, Q4 outlook |
| `03-pinecrest-fulfillment-msa.md` | HAL-LEG-007 | Vendor Contract | 3PL agreement: fees, SLAs, service credits, peak-season change freeze, termination |
| `04-ridgeline-2-launch-plan.md` | HAL-PRD-022 | Product Launch Plan | Tent specs, unit economics, manufacturing, marketing budget, launch risks |
| `05-labor-day-outage-postmortem.md` | HAL-OPS-031 | Incident Postmortem | September 5 warehouse system outage: timeline, root cause, contract impact, actions |

The documents share facts and refer to each other. For example, the outage in the postmortem breaches a clause in the vendor contract, explains the revenue miss in the QBR, and is a risk in the launch plan. That makes them useful for testing questions that need more than one document.

`data/eval_questions.md` lists 15 test questions with expected answers and source sections, 7 of them multi-document.

## How it works

1. Each Markdown file is parsed into metadata and body (`src/rag.py`).
2. Bodies are split into chunks at each `##` heading, giving about 49 chunks in total.
3. Chunks are embedded with `sentence-transformers/all-MiniLM-L6-v2` and indexed in FAISS.
4. A query returns the top-k most similar chunks, each with its document ID and section.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python app.py "What service credit does Pinecrest owe for September?"
python app.py --context "Was Pinecrest allowed to change the WMS on Labor Day weekend?"
python app.py --demo
```

Options: `--top-k N` sets the number of passages to retrieve; `--context` prints the full retrieved text.

## Adding or editing documents

Drop a new `.md` file into `data/docs/` with front matter and `##` sections, and it will be picked up the next time you run the app. Nothing else needs to change.

## Next steps

- Pass the retrieved context to an LLM (such as Claude) to generate the final answer.
- Score retrieval automatically against `data/eval_questions.md`.
- Try smaller chunks, hybrid keyword and vector search, or a different embedding model.
