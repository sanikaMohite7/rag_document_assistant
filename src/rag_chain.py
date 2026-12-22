from typing import List, Dict
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI

def generate_answer(
    query: str,
    relevant_docs: List[Document],
    chat_history: List[Dict[str, str]],
    api_key: str
) -> str:
    context_blocks = []
    for doc in relevant_docs:
        source = doc.metadata.get("source_name", "Document")
        loc_num = doc.metadata.get("page", 0) + 1
        loc_label = "Row" if source.lower().endswith(".csv") else "Page"
        context_blocks.append(f"[Source: {source}, {loc_label} {loc_num}]\n{doc.page_content}")

    formatted_context = "\n\n---\n\n".join(context_blocks)

    recent_history = "\n".join(
        f"{msg['role'].capitalize()}: {msg['content']}"
        for msg in chat_history[-6:]
    )

    prompt = f"""You are DocuMind AI, a friendly, articulate, and intelligent virtual assistant.
Your job is to help users understand information from their uploaded documents naturally—just like an experienced human support specialist.

Guidelines:
1. Conversational & Helpful: Respond warmly to greetings (e.g., "Hi", "Thanks") and explain answers clearly in well-structured sentences or bullet points when listing multiple rules.
2. Strictly Grounded: Base all factual answers strictly on the Context below. Never invent policies, numbers, or facts.
3. Natural Citations: Include subtle, clean source citations at the end of factual statements, e.g., *(APEX SOLUTIONS PVT.docx, Page 1)*.
4. Graceful Fallback: If the answer is not in the Context, say politely: "I checked the uploaded documents, and I don't see information about that. Feel free to ask about another policy or upload an additional file!"

Conversation History:
{recent_history}

Document Context:
{formatted_context}

User: {query}
DocuMind AI:"""

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.35,
        google_api_key=api_key
    )
    response = llm.invoke(prompt)
    if isinstance(response.content, list):
        return "".join(
            block.get("text", "") for block in response.content if isinstance(block, dict)
        )
    return str(response.content)
