from fastapi import APIRouter

from app.api.schemas.evaluation_schema import (
    EvaluationRequest,
    EvaluationResponse,
)
from app.services.evaluation_service import EvaluationService

router = APIRouter()


@router.post(
    "/metrics",
    response_model=EvaluationResponse,
)
async def metrics(
    request: EvaluationRequest,
):
    return EvaluationService.calculate(
        retrieved=request.retrieved,
        relevant=request.relevant,
    )