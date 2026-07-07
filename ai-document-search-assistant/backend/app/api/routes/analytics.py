from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.schemas.analytics_schema import AnalyticsResponse
from app.dependencies import get_db
from app.services.analytics_service import AnalyticsService

router = APIRouter()


@router.get(
    "/dashboard",
    response_model=AnalyticsResponse,
)
async def dashboard(
    db: Session = Depends(get_db),
):
    return AnalyticsService.get_dashboard_data(db)