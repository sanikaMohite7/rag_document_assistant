🤖 DocuMind AI — Enterprise Document Knowledge Assistant

### 🌐 Live Demo: https://ragdocumentassistant-dpxzhtpzu5zp3zcuxs4qvr.streamlit.app/


DocuMind AI is a production-ready Retrieval-Augmented Generation (RAG) web application built with Python, LangChain, Google Gemini, FAISS, and Streamlit. It allows businesses to upload internal policies, SOPs, product catalogs, and spreadsheets—turning static files into a conversational AI assistant with verified source citations.

✨ Key Features

• Multi-Format Knowledge Base: Seamlessly ingests and indexes .pdf, .docx, and .csv files together.
• Persistent Vector Storage: Saves processed embeddings locally using FAISS, keeping your knowledge base active across sessions without re-uploading.
• Zero-Hallucination Grounding: Strictly answers questions using uploaded context and gracefully declines out-of-scope queries.
• Verified Inline Citations: Every factual response includes exact file names and page or row numbers (e.g., Company_Policy.pdf, Page 2).
• Conversational Memory: Remembers recent turns in the chat for natural follow-up questions.

🛠️ Tech Stack

• Frontend: Streamlit
• AI Orchestration: LangChain
• LLM & Embeddings: Google Gemini (gemini-3.5-flash-lite & models/gemini-embedding-001)
• Vector Database: FAISS (Local Persistent Index)

📂 Project Structure

rag-document-assistant/
├── app.py                  # Streamlit chat UI & session management
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── faiss_index/            # Saved FAISS vector database & file metadata
└── src/
    ├── __init__.py
    ├── document_loader.py  # Multi-format parsing & recursive text chunking
    ├── vector_store.py     # FAISS index creation, persistence & retrieval
    └── rag_chain.py        # Conversational prompt engineering & citation logic


🚀 Local Setup & Installation

1. Clone the repository:bash
git clone https://github.com
cd rag-document-assistant
Use code with caution.
2. Create and activate a virtual environment:bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
Use code with caution.
3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
4. Configure your API key:
Create a .env file in the root directory and add your Google AI Studio key:text
GOOGLE_API_KEY=your_gemini_api_key_here
Use code with caution.
5. Run the application:bash
streamlit run app.py
Use code with caution.



