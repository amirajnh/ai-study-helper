"""
Step 6: Web app

Run with:  streamlit run app.py
(Ollama must be running, with llama3.2 and nomic-embed-text pulled.)
"""

import streamlit as st

from src.pdf_reader import extract_text
from src.quiz import generate_quiz
from src.rag import answer_question, build_index, find_relevant_chunks, split_into_chunks
from src.summarizer import summarize_lecture

st.set_page_config(page_title="AI Study Helper", page_icon="📚", layout="centered")


def ollama_error(error: Exception) -> None:
    st.error(
        "Could not reach the local AI model. Is Ollama running, and did you run "
        "`ollama pull llama3.2` and `ollama pull nomic-embed-text`?\n\n"
        f"Details: {error}"
    )


# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Settings")
    language = st.selectbox("Answer language", ["English", "German"])
    num_questions = st.slider("Quiz questions", 3, 10, 5)
    st.caption("🔒 Runs 100% locally with Ollama. Your PDFs never leave your computer.")

# ---------- Header + upload ----------
st.title("📚 AI Study Helper")
st.write("Upload a lecture PDF to get a summary, quiz questions and a Q&A chat.")

uploaded_file = st.file_uploader("Upload a lecture PDF", type="pdf")
if uploaded_file is None:
    st.stop()

# Re-read the PDF only when a new file is uploaded.
file_id = f"{uploaded_file.name}-{uploaded_file.size}"
if st.session_state.get("file_id") != file_id:
    pages = extract_text(uploaded_file)
    st.session_state.clear()
    st.session_state.file_id = file_id
    st.session_state.pages = pages
    st.session_state.chunks = split_into_chunks(pages)
    st.session_state.messages = []

pages = st.session_state.pages
full_text = "\n\n".join(pages)
if not full_text.strip():
    st.warning("No text found in this PDF. Scanned PDFs (images) are not supported yet.")
    st.stop()

st.success(f"✅ {uploaded_file.name}: {len(pages)} pages, {len(st.session_state.chunks)} chunks")

tab_summary, tab_quiz, tab_chat = st.tabs(["📝 Summary", "❓ Quiz", "💬 Chat"])

# ---------- Summary ----------
with tab_summary:
    if st.button("Generate summary", type="primary"):
        try:
            with st.spinner("Summarizing the lecture... (local models can take a minute)"):
                st.session_state.summary = summarize_lecture(pages, language)
        except Exception as error:  # noqa: BLE001
            ollama_error(error)
    if "summary" in st.session_state:
        st.markdown(st.session_state.summary)
        st.download_button("⬇️ Download summary", st.session_state.summary,
                           file_name="summary.md")

# ---------- Quiz ----------
with tab_quiz:
    if st.button("Generate quiz", type="primary"):
        try:
            with st.spinner("Creating quiz questions..."):
                st.session_state.quiz = generate_quiz(full_text, num_questions, language)
            st.session_state.pop("quiz_checked", None)
        except Exception as error:  # noqa: BLE001
            ollama_error(error)

    quiz = st.session_state.get("quiz")
    if quiz == []:
        st.warning("The model did not return valid questions. Please try again.")
    elif quiz:
        with st.form("quiz_form"):
            answers = []
            for i, q in enumerate(quiz):
                answers.append(st.radio(f"**{i + 1}. {q['question']}**", q["options"],
                                        index=None, key=f"q{i}"))
            submitted = st.form_submit_button("Check answers")
        if submitted:
            score = 0
            for i, (q, given) in enumerate(zip(quiz, answers)):
                if given == q["answer"]:
                    score += 1
                    st.success(f"{i + 1}. Correct! {q['explanation']}")
                else:
                    st.error(f"{i + 1}. Correct answer: **{q['answer']}**. {q['explanation']}")
            st.metric("Your score", f"{score} / {len(quiz)}")

# ---------- Chat (RAG) ----------
with tab_chat:
    st.caption("Ask anything about this lecture. Answers come only from your PDF, with page numbers.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    with st.form("chat_form", clear_on_submit=True):
        question = st.text_input("Your question", placeholder="e.g. What is a deadlock?")
        asked = st.form_submit_button("Ask")

    if asked and question.strip():
        try:
            if "index" not in st.session_state:
                with st.spinner("Indexing the lecture (only once per PDF)..."):
                    st.session_state.index = build_index(st.session_state.chunks)
            with st.spinner("Searching the lecture and thinking..."):
                relevant = find_relevant_chunks(question, st.session_state.chunks,
                                                st.session_state.index)
                answer = answer_question(question, relevant, language)
            sources = ", ".join(sorted({f"p. {c['page']}" for c in relevant}))
            st.session_state.messages.append({"role": "user", "content": question})
            st.session_state.messages.append(
                {"role": "assistant", "content": f"{answer}\n\n*Sources: {sources}*"})
            st.rerun()
        except Exception as error:  # noqa: BLE001
            ollama_error(error)
