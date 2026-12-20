# AI Learning: RAG from Scratch with Evaluation

A retrieval-augmented generation (RAG) pipeline built from scratch in Python, without
LangChain or LlamaIndex, so every step is visible and testable. It answers questions
about a small set of documents (Java and Python notes), cites its sources, and says
"I don't know" when the answer isn't in the documents.

This repository tracks my progress through an AI engineering roadmap, from basic
retrieval to evaluation, hybrid search, agents and deployment.

**Video walkthroughs:** [AI Whiteboard Academy on YouTube](https://www.youtube.com/@AIWhiteboardAcademy), where each topic in this repo is explained step by step. Start with [Episode 1: How to Become an AI Engineer](https://youtu.be/2_BV0mLJ_bw).

## How it works

```
documents ──► chunk ──► embed ──► store in Chroma
                                        │
question ──► embed ──► similarity search ┘──► top-k chunks ──► LLM answer + sources
```

1. **Load** text documents from `data/`
2. **Chunk** them into overlapping word windows (`chunker.py`)
3. **Embed** each chunk with OpenAI `text-embedding-3-small` (`embedding.py`)
4. **Store** chunks, embeddings and metadata in a persistent Chroma collection using cosine distance (`vector_store.py`)
5. **Retrieve** the most similar chunks for a question (`retriever.py`)
6. **Answer** with `gpt-4o-mini`, using only the retrieved context, and show sources
7. **Evaluate** retrieval against a labeled question set (`evaluate.py`)

## Project structure

```
data/
  java.txt, python.txt          Source documents
foundation/
  token_counter.py              Token counting with tiktoken: words vs. tokens vs. characters
  prompt_roles.py               System vs. user roles, chat memory, few-shot, prompt injection test
  structured_output.py          Plain JSON vs. JSON mode vs. strict JSON schema, Pydantic validation
rag-evaluation/
  rag.py                        Builds the knowledge base (load, chunk, embed, store)
  full_rag.py                   Ask questions and get grounded answers with sources
  evaluate.py                   Scores retrieval against the evaluation set
  evaluation_dataset.py         Labeled test questions and expected sources
  chunker.py                    Word-based chunking with overlap
  embedding.py                  OpenAI embeddings
  vector_store.py               Chroma create, load and search
  retriever.py                  Top-k retrieval for a question
  client.py                     OpenAI client setup
  document_loader.py            File loading
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
```

Create a `.env` file in the project root (it is git-ignored):

```
OPENAI_API_KEY=your-key-here
LOAD_TEXT_FILE_PATH_JAVA=./data/java.txt
LOAD_TEXT_FILE_PATH_PYTHON=./data/python.txt
```

## Run

Run these from the project root:

```bash
python rag-evaluation/rag.py         # build the vector store
python rag-evaluation/full_rag.py    # ask a question
python rag-evaluation/evaluate.py    # score retrieval
```

Foundation experiments (run any of them the same way):

```bash
python foundation/token_counter.py
python foundation/prompt_roles.py
python foundation/structured_output.py
```

## Roadmap progress

**Phase 1: Foundations** (complete)

| Topic | Status |
|---|---|
| Tokens and context windows | ✅ |
| Embedding vectors | ✅ |
| Cosine similarity / distance | ✅ |
| Prompt roles (system / user) | ✅ |
| Structured JSON output | ✅ |

**Phase 2: Production-oriented RAG** (in progress)

| Topic | Status |
|---|---|
| Basic from-scratch RAG | ✅ |
| Threshold selection and filtering | ✅ |
| No-context handling ("I don't know") | ✅ |
| Metadata filtering | ✅ |
| Multi-document retrieval | ✅ |
| Relevant vs. unrelated query testing | ⬜ |
| RAG evaluation with a 25–30 question set | 🔄 In progress |
| Citations | ⬜ |
| BM25 keyword retrieval | ⬜ |
| Hybrid retrieval | ⬜ |
| Reranking | ⬜ |
| Monitoring, latency and cost | ⬜ |

**Later phases:** LangChain / LlamaIndex + API, agents and tool calling, production deployment.

## Results

Retrieval comparison on the evaluation set (filled in as each method is added):

| Retrieval method | Recall@3 | Faithfulness | Avg. latency | Cost per query |
|---|---|---|---|---|
| Vector only (baseline) | – | – | – | – |
| BM25 only | – | – | – | – |
| Hybrid | – | – | – | – |
| Hybrid + reranking | – | – | – | – |

## Tech

Python · OpenAI API (embeddings, chat, structured outputs) · ChromaDB · tiktoken · Pydantic · python-dotenv
