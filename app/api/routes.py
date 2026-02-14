from fastapi import APIRouter
from app.models.schemas import CallRequest, CallResponse
from app.services.openai_service import chat

router = APIRouter()


@router.post("/call", response_model=CallResponse)
def handle_call(data: CallRequest):
    reply = chat(data.session_id, data.message)
    return {"reply": reply}
