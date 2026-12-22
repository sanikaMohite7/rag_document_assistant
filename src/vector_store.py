import os
import json
from typing import List, Tuple, Optional
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

INDEX_DIR = "faiss_index"
META_FILE = os.path.join(INDEX_DIR, "files.json")

def _get_embeddings(api_key: str) -> GoogleGenerativeAIEmbeddings:
    return GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=api_key
    )

def build_vector_store(chunks: List[Document], file_names: List[str], api_key: str) -> FAISS:
    embeddings = _get_embeddings(api_key)
    vector_store = FAISS.from_documents(chunks, embeddings)
    os.makedirs(INDEX_DIR, exist_ok=True)
    vector_store.save_local(INDEX_DIR)
    with open(META_FILE, "w", encoding="utf-8") as f:
        json.dump(file_names, f)
    return vector_store

def load_saved_vector_store(api_key: str) -> Tuple[Optional[FAISS], List[str]]:
    if os.path.exists(INDEX_DIR) and os.path.exists(META_FILE):
        embeddings = _get_embeddings(api_key)
        vector_store = FAISS.load_local(
            INDEX_DIR, embeddings, allow_dangerous_deserialization=True
        )
        with open(META_FILE, "r", encoding="utf-8") as f:
            file_names = json.load(f)
        return vector_store, file_names
    return None, []

def retrieve_context(vector_store: FAISS, query: str, k: int = 4) -> List[Document]:
    retriever = vector_store.as_retriever(search_kwargs={"k": k})
    return retriever.invoke(query)
