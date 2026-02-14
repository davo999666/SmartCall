from pydantic import BaseModel


class CallRequest(BaseModel):
    message: str
    session_id: str


class CallResponse(BaseModel):
    reply: str
