# 🧠 RAG-Based SaaS Billing & Refund Assistant (HITL)

## 🚀 Overview

This project is a **decision-aware AI system** that combines:

- Retrieval-Augmented Generation (RAG)  
- LangGraph workflow orchestration  
- Human-in-the-Loop (HITL)  

The system answers billing-related queries using a PDF knowledge base, while ensuring that sensitive financial actions like refunds require human approval.

---

## 🏗️ Architecture

User Query → Intent Router →

→ Billing Query:  
Retrieve (ChromaDB) → LLM → Answer  

→ Refund Request:  
Pause → Human Approval → Resume → Response  

→ Out-of-Scope:  
Fallback Response  

---

## ⚙️ Tech Stack

- LangGraph  
- LangChain  
- ChromaDB  
- Ollama (Phi-3 Mini)  
- Sentence Transformers  

---

## 🧱 Features

- 📄 PDF-based knowledge retrieval  
- 🔍 Semantic search using embeddings  
- 🧠 Intent routing (billing / refund / out-of-scope)  
- 🔁 Graph-based workflow using LangGraph  
- 🛑 HITL checkpoint for sensitive queries  
- 💻 Fully local system (no APIs required)

---

## 🎥 Demo

https://drive.google.com/file/d/18kmeEKfoN4WCubxXUy_zksCONlgnVYvz/view?usp=drive_link

---

## 📄 Documentation

- [High-Level Design (HLD)](./docs/HLD.pdf)  
- [Low-Level Design (LLD)](./docs/LLD.pdf)  
- [Technical Documentation](./docs/Technical_Documentation.pdf)  

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main.py

💡 Example Queries
How much for the Pro plan?
I want a refund for my $200 Enterprise plan
What is the weather today?

🧠 Key Idea

Not all AI decisions should be automated.

This system separates:

Information retrieval → automated (RAG)
Financial decisions → human-controlled (HITL)

This ensures safety and reliability in real-world AI systems.

📁 Project Structure
src/
  rag/
  graph/
  hitl/
data/
docs/
scripts/
tests/

📌 Notes
Fully local setup using Ollama (no external APIs)
Optimized for systems with limited GPU (e.g., RTX 3050)
Designed for safe AI deployment in financial workflows
⭐ If you found this useful

Give it a star ⭐ and feel free to connect!
