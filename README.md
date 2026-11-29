# 📚 AI Study Helper

Turn lecture slides into a personal study buddy. Upload a lecture PDF and the AI Study Helper creates **summaries**, **quiz questions** and lets you **ask questions about the material**, with answers based only on your own lecture notes.

🔒 **Runs 100% locally** with [Ollama](https://ollama.com): no API key, no costs, and your documents never leave your computer.

> 🚧 **Work in progress.** I'm building this step by step. Follow the roadmap below!

## ✨ Planned features
- 📄 Upload lecture PDFs and extract the text
- 📝 Generate short **summaries** per lecture or chapter
- ❓ Create **quiz questions** (multiple choice & open questions) for exam prep
- 💬 **Chat with your lecture notes**: ask questions and get answers with the source page (RAG)
- 🌍 Works with **German and English** material
- 🖥️ Simple web interface with **Streamlit**

## 🛠️ Tech stack
Python · Ollama (local LLM: llama3.2) · Local embeddings (nomic-embed-text) · RAG · NumPy · Streamlit · pypdf

## 🗺️ Roadmap
- [ ] **Step 1: PDF reading.** Extract text from a lecture PDF, page by page
- [ ] **Step 2: Summaries.** Send chunks to the local LLM and get clean summaries
- [ ] **Step 3: Quiz generator.** Create quiz questions with answers as JSON
- [ ] **Step 4: Embeddings.** Split text into chunks and create embeddings locally
- [ ] **Step 5: Q&A chat (RAG).** Answer questions using only the relevant lecture chunks, with page references
- [ ] **Step 6: Web app.** Streamlit interface: upload → summary → quiz → chat

## 📁 Project structure
```
ai-study-helper/
├── data/             # your lecture PDFs (ignored by Git)
├── notebooks/        # experiments
├── src/
│   ├── pdf_reader.py
│   ├── summarizer.py
│   ├── quiz.py
│   └── rag.py
├── app.py            # Streamlit app
├── requirements.txt
└── README.md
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

## 👩‍💻 Author
**Amira**, CS student at Leibniz Universität Hannover · [GitHub](https://github.com/amirajnh)
