from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.api.schemas.document_schema import DocumentResponse
from app.dependencies import get_db
from app.services.document_service import DocumentService

router = APIRouter()


@router.post(
    "/",
    response_model=DocumentResponse,
)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return await DocumentService.save_file(
        db=db,
        file=file,
    )