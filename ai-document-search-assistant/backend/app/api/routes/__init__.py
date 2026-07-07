from fastapi import APIRouter

from app.api.routes import (
    analytics,
    evaluation,
    health,
    rag,
    search,
    upload,
)

router = APIRouter()

router.include_router(
    health.router,
    prefix="/health",
    tags=["Health"],
)

router.include_router(
    upload.router,
    prefix="/upload",
    tags=["Upload"],
)

router.include_router(
    search.router,
    prefix="/search",
    tags=["Search"],
)

router.include_router(
    rag.router,
    prefix="/rag",
    tags=["RAG"],
)

router.include_router(
    analytics.router,
    prefix="/analytics",
    tags=["Analytics"],
)

router.include_router(
    evaluation.router,
    prefix="/evaluation",
    tags=["Evaluation"],
)