# 📚 AI Study Helper

![tests](https://github.com/amirajnh/ai-study-helper/actions/workflows/tests.yml/badge.svg)

Turn lecture slides into a personal study buddy. Upload a lecture PDF and the AI Study Helper creates **summaries**, **quiz questions** and lets you **chat with the lecture**, with answers based only on your own material and the page numbers they came from.

🔒 **Runs 100% locally** with [Ollama](https://ollama.com): no API key, no costs, and your documents never leave your computer.

## ✨ Features
- 📄 **PDF reading:** extracts and cleans the text of every page
- 📝 **Summaries:** map-reduce summarization, so long lectures fit a small local model
- ❓ **Quiz generator:** multiple-choice questions as JSON, with validation and automatic retries when the model returns broken output
- 💬 **Q&A chat (RAG):** finds the most relevant parts of the lecture with embeddings and answers with page references
- 🌍 Answers in **English or German**
- 🖥️ Web interface built with **Streamlit**
- ✅ **21 unit tests** (pytest) that run without a model, plus CI with GitHub Actions

## 🧠 How it works

```
PDF ──► pdf_reader ──► pages
                         │
          ┌──────────────┼──────────────────────┐
          ▼              ▼                      ▼
     summarizer        quiz                    rag
   (group pages →   (prompt → JSON →    (chunks → embeddings →
    summarize →      validate → retry)   cosine similarity → top 3
    combine)                              chunks → answer + pages)
          └──────────────┼──────────────────────┘
                         ▼
                 llm.py (Ollama: llama3.2, nomic-embed-text)
```

**RAG (Retrieval-Augmented Generation)** is like an open-book exam: instead of answering from memory, the model first looks up the most relevant passages of *your* lecture and answers only from them. This reduces made-up answers and lets the app show where each answer comes from.

## 🛠️ Tech stack
Python · Ollama (llama3.2, nomic-embed-text) · RAG · NumPy · pypdf · Streamlit · pytest · GitHub Actions

## 📁 Project structure
```
ai-study-helper/
├── app.py               # Streamlit web app
├── src/
│   ├── llm.py           # all calls to the local models
│   ├── pdf_reader.py    # PDF → list of page texts
│   ├── summarizer.py    # map-reduce summaries
│   ├── quiz.py          # quiz generation + JSON validation
│   └── rag.py           # chunking, embeddings, retrieval, answers
├── tests/               # pytest unit tests (no model needed)
├── data/                # your lecture PDFs (ignored by Git)
└── requirements.txt
```

## 🚀 Getting started
1. Install [Ollama](https://ollama.com/download) and download the models:
```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```
2. Set up the project:
```bash
git clone https://github.com/amirajnh/ai-study-helper.git
cd ai-study-helper
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
3. Run the app:
```bash
streamlit run app.py
```
4. Run the tests:
```bash
pytest
```

## 🔭 Ideas for the future
- Evaluate retrieval quality with a set of questions with known answers
- Support scanned PDFs with OCR
- Save summaries and quizzes per course
- FastAPI backend + custom frontend

## 👩‍💻 Author
**Amira**, CS student at Leibniz Universität Hannover · [GitHub](https://github.com/amirajnh)
