from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.schemas.search_schema import SearchRequest, SearchResponse
from app.dependencies import get_db
from app.services.retrieval_service import RetrievalService

router = APIRouter()


@router.post("/tfidf", response_model=SearchResponse)
async def tfidf_search(
    request: SearchRequest,
    db: Session = Depends(get_db),
):
    return RetrievalService.tfidf_search(
        db=db,
        query=request.query,
        top_k=request.top_k,
    )


@router.post("/semantic", response_model=SearchResponse)
async def semantic_search(
    request: SearchRequest,
    db: Session = Depends(get_db),
):
    return RetrievalService.semantic_search(
        db=db,
        query=request.query,
        top_k=request.top_k,
    )


@router.post("/hybrid", response_model=SearchResponse)
async def hybrid_search(
    request: SearchRequest,
    db: Session = Depends(get_db),
):
    return RetrievalService.hybrid_search(
        db=db,
        query=request.query,
        top_k=request.top_k,
    )