from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.schemas.rag_schema import (
    RAGRequest,
    RAGResponse,
)
from app.dependencies import get_db
from app.services.rag_service import RAGService

router = APIRouter()


@router.post(
    "/query",
    response_model=RAGResponse,
)
async def query(
    request: RAGRequest,
    db: Session = Depends(get_db),
):
    return RAGService.query(
        db=db,
        query=request.query,
        top_k=request.top_k,
        max_context_length=request.max_context_length,
    )