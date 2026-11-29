"""
Step 6: Web app

Run with:  streamlit run app.py
"""

import streamlit as st

st.set_page_config(page_title="AI Study Helper", page_icon="📚")
st.title("📚 AI Study Helper")
st.write("Upload a lecture PDF to get a summary, quiz questions and a Q&A chat.")

uploaded_file = st.file_uploader("Upload a lecture PDF", type="pdf")

if uploaded_file is not None:
    st.success(f"Uploaded: {uploaded_file.name}")

    tab_summary, tab_quiz, tab_chat = st.tabs(["📝 Summary", "❓ Quiz", "💬 Chat"])

    with tab_summary:
        st.info("TODO: show the summary here (Step 2)")

    with tab_quiz:
        st.info("TODO: show quiz questions here (Step 3)")

    with tab_chat:
        st.info("TODO: add the Q&A chat here (Step 5)")
