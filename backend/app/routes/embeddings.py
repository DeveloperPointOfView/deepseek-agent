from fastapi import APIRouter, Depends, HTTPException
from app.core.deepseek import DeepseekAPI
from app.core.dependencies import get_deepseek
from pydantic import BaseModel

router = APIRouter()


class EmbeddingRequest(BaseModel):
    text: str
    model: str = "deepseek-embedding"


@router.post("/embeddings")
async def create_embedding(request: EmbeddingRequest, deepseek: DeepseekAPI = Depends(get_deepseek)):
    try:
        response = await deepseek.create_embedding(
            text=request.text,
            model=request.model,
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))