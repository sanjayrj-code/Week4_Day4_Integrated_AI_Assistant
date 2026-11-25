
from fastapi import APIRouter, HTTPException
from requests.exceptions import RequestException

from app.models import ChatRequest, ChatResponse
from app.services.rag import retrieve_documents, build_context
from app.services.llm import generate_answer

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

conversation_history = {}
MAX_HISTORY = 5


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id = request.session_id
    message = request.message

    history = conversation_history.get(session_id, [])

    # Retrieve document chunks if available
    chunks = retrieve_documents(message)

    context = build_context(chunks) if chunks else (
        "No relevant document context was found. "
        "Use the CRM tool if the question requires customer information."
    )

    try:
        answer = generate_answer(
    message=message,
    context=context,
    history=history,
    customer_id=request.customer_id
)
    except RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"OpenRouter API request failed: {str(error)}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"AI response generation failed: {str(error)}"
        )

    history.append({
        "user": message,
        "assistant": answer
    })

    conversation_history[session_id] = history[-MAX_HISTORY:]

    sources = [
        {
            "filename": chunk["filename"],
            "page": chunk["page"]
        }
        for chunk in chunks
    ]

    return ChatResponse(
        answer=answer,
        sources=sources
    )
