from fastapi import APIRouter
from pydantic import BaseModel

from app.services.bedrock_service import generate_response
from app.services.pinecone_service import search_documents

router = APIRouter()

# 🔥 Simple in-memory conversation store
conversation_memory = {}


class ChatRequest(BaseModel):
    question: str
    session_id: str  # required for conversation tracking


@router.post("/chat")
def chat(request: ChatRequest):

    session_id = request.session_id

    # 🔹 Initialize memory for new session
    if session_id not in conversation_memory:
        conversation_memory[session_id] = []

    # 🔍 Retrieve relevant documents
    matches, max_score = search_documents(request.question)

    # 🔒 Guardrail threshold
    if max_score < 0.60:
        return {
            "answer": "I do not have sufficient information in the HR documents to answer this question.",
            "sources": [],
            "confidence": round(max_score, 2)
        }

    # Sort best first
    matches = sorted(matches, key=lambda x: x["_score"], reverse=True)

    # Build RAG context
    rag_context = "\n\n".join(
        [m["fields"]["text"] for m in matches[:5]]
    )

    # 🔥 Add last 3 conversation turns
    past_conversation = "\n".join(
        conversation_memory[session_id][-6:]  # last 3 Q&A pairs
    )

    full_context = f"""
Previous Conversation:
{past_conversation}

HR Context:
{rag_context}
"""

    # Generate answer
    answer = generate_response(full_context, request.question)

    # Save conversation
    conversation_memory[session_id].append(f"User: {request.question}")
    conversation_memory[session_id].append(f"Assistant: {answer}")

    # Extract clean source names
    sources = list(set(
        m["fields"]["source"].split("\\")[-1]
        for m in matches[:5]
    ))

    return {
        "answer": answer,
        "sources": sources,
        "confidence": round(max_score, 2)
    }
