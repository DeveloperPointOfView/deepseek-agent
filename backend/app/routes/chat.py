from fastapi import APIRouter, Depends, HTTPException
from app.core.deepseek import DeepseekAPI
from app.core.dependencies import get_deepseek
from pydantic import BaseModel
from typing import List, Dict

router = APIRouter()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    temperature: float = 0.7
    max_tokens: int = None

@router.post("/chat/completions")
async def create_chat_completion(request: ChatRequest, deepseek: DeepseekAPI = Depends(get_deepseek)):
    try:
        messages = [msg.dict() for msg in request.messages]
        response = await deepseek.chat_completion(
            messages=messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))