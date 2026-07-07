from pathlib import Path
import shutil
from uuid import uuid4

from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.schemas.document_schema import DocumentCreate
from app.models.document import Document
from app.services.index_manager import vector_store
from app.services.preprocessing_service import PreprocessingService
from app.utils.file_parser import FileParser

UPLOAD_DIRECTORY = Path("storage/uploads")
UPLOAD_DIRECTORY.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}


class DocumentService:

    @staticmethod
    def validate_file(file: UploadFile) -> None:
        extension = Path(file.filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Only PDF, DOCX and TXT files are allowed.",
            )

    @staticmethod
    async def save_file(
        db: Session,
        file: UploadFile,
    ) -> Document:

        DocumentService.validate_file(file)

        extension = Path(file.filename).suffix.lower()

        unique_filename = f"{uuid4().hex}{extension}"

        file_path = UPLOAD_DIRECTORY / unique_filename

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract text from uploaded document
        text = FileParser.extract_text(file_path)

        # Preprocess text for NLP pipeline
        processed_text = PreprocessingService.preprocess(text)

        document_data = DocumentCreate(
            filename=file.filename,
            filetype=extension,
            filepath=str(file_path),
            word_count=len(text.split()),
            language="English",
            content=text,
            processed_content=processed_text,
        )

        document = Document(**document_data.model_dump())

        db.add(document)
        db.commit()
        db.refresh(document)

        # Update retrieval indexes after successful upload
        vector_store.rebuild_index(db)

        return document