
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    session_id: str = Field(..., min_length=1)
    customer_id: int | None = Field(default=None, gt=0)


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict] = Field(default_factory=list)


from typing import Literal


class DraftEmailRequest(BaseModel):
    session_id: str = Field(..., min_length=1)
    tone: Literal["formal", "friendly"] = "formal"


class DraftEmailResponse(BaseModel):
    subject: str
    body: str
