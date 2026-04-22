# SaaS Billing and Refund Assistant (RAG + LangGraph + HITL)

## Recommended local setup
1. Create virtual environment
2. Activate it
3. Install dependencies from requirements.txt
4. Copy .env.example to .env and fill credentials

## High-level structure

- src/api: FastAPI routes and request handlers
- src/core: config, logging, shared utilities
- src/rag: document loading, chunking, embedding, retrieval
- src/graph: LangGraph states, nodes, and workflow edges
- src/hitl: human approval/review checkpoints
- src/services: billing and refund business logic
- src/models: Pydantic request and response schemas
- data/raw_docs: policy PDFs and knowledge base source docs
- data/vectorstore: Chroma persisted index
- scripts: one-off scripts (ingest, reindex, seed data)
- tests: unit and integration tests
