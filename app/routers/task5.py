
from fastapi import APIRouter, HTTPException
from requests.exceptions import RequestException

from app.models import DraftEmailRequest, DraftEmailResponse
from app.routers.task2 import conversation_history
from app.services.llm import generate_email_draft

router = APIRouter(
    prefix="/draft-email",
    tags=["Email Draft"]
)


@router.post("", response_model=DraftEmailResponse)
def draft_email(request: DraftEmailRequest):

    history = conversation_history.get(request.session_id, [])

    if not history:
        raise HTTPException(
            status_code=404,
            detail="No conversation history found for this session."
        )

    try:
        draft = generate_email_draft(
            history=history,
            tone=request.tone
        )

        return DraftEmailResponse(**draft)

    except RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"OpenRouter API request failed: {str(error)}"
        )

    except ValueError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
