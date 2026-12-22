import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from src.document_loader import process_uploaded_files
from src.vector_store import build_vector_store, load_saved_vector_store, retrieve_context
from src.rag_chain import generate_answer

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env", override=True)

st.set_page_config(
    page_title="DocuMind AI | Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="centered"
)

api_key = os.getenv("GOOGLE_API_KEY", "").strip()

if not api_key:
    st.error("Missing GOOGLE_API_KEY in your .env file. Add it and restart the app.")
    st.stop()

if "vector_store" not in st.session_state:
    saved_store, saved_files = load_saved_vector_store(api_key)
    st.session_state.vector_store = saved_store
    st.session_state.indexed_files = saved_files

if "messages" not in st.session_state:
    if st.session_state.indexed_files:
        welcome_text = (
            f"Welcome back! I have **{len(st.session_state.indexed_files)} document(s)** loaded and ready. "
            "Ask me anything about your policies, schedules, or data!"
        )
    else:
        welcome_text = (
            "Hello! Upload your company documents in the sidebar and click **Process Documents**. "
            "Once ready, I can answer any question about them."
        )
    st.session_state.messages = [{"role": "assistant", "content": welcome_text}]

with st.sidebar:
    st.title("🤖 DocuMind AI")
    st.caption("Enterprise Document Assistant")
    st.divider()

    uploaded_files = st.file_uploader(
        "Update Knowledge Base (.pdf, .docx, .csv)",
        type=["pdf", "docx", "csv"],
        accept_multiple_files=True
    )

    if st.button("Process & Save Documents", type="primary", use_container_width=True):
        if not uploaded_files:
            st.error("Please select at least one file first.")
        else:
            with st.spinner("Training assistant & saving knowledge base..."):
                chunks = process_uploaded_files(uploaded_files)
                if not chunks:
                    st.warning("Could not extract text from the uploaded files.")
                else:
                    file_names = [f.name for f in uploaded_files]
                    st.session_state.vector_store = build_vector_store(chunks, file_names, api_key)
                    st.session_state.indexed_files = file_names
                    st.session_state.messages = [
                        {
                            "role": "assistant",
                            "content": f"All set! I've learned **{len(file_names)} document(s)** and saved them for future sessions. How can I help you today?"
                        }
                    ]
                    st.rerun()

    if st.session_state.indexed_files:
        st.divider()
        st.markdown("**🟢 Active Saved Knowledge Base**")
        for fname in st.session_state.indexed_files:
            st.caption(f"📄 {fname}")

    st.divider()
    if st.button("New Conversation", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Fresh chat started! What would you like to know from your documents?"
            }
        ]
        st.rerun()

st.markdown("### 💬 AI Knowledge Assistant")
st.caption("Smart, conversational answers grounded in your documents")
st.divider()

for message in st.session_state.messages:
    avatar = "🤖" if message["role"] == "assistant" else "👤"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything about your documents..."):
    if st.session_state.vector_store is None:
        st.warning("👈 Please upload your documents in the sidebar and click **Process & Save Documents** first.")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Thinking..."):
                relevant_docs = retrieve_context(st.session_state.vector_store, prompt)
                answer = generate_answer(
                    query=prompt,
                    relevant_docs=relevant_docs,
                    chat_history=st.session_state.messages[:-1],
                    api_key=api_key
                )
                st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})
