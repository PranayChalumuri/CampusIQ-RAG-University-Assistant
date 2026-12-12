
"""Chat endpoint for the CampusIQ university assistant."""

import logging

from botocore.exceptions import BotoCoreError, ClientError
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.bedrock import ask_campusiq

logger = logging.getLogger(__name__)

router = APIRouter(tags=["chat"])


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=2000,
        description="Question asked by the student",
    )


@router.post("/chat")
def chat(request: ChatRequest) -> dict:
    """Answer a student question using the university knowledge base."""

    try:
        return ask_campusiq(request.question)

    except (ClientError, BotoCoreError):
        logger.exception("AWS Bedrock request failed")
        raise HTTPException(
            status_code=502,
            detail="CampusIQ could not retrieve or generate an answer. "
                   "Please check AWS authentication and permissions.",
        )
