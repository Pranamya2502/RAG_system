from datetime import datetime

from pydantic import BaseModel


class DocumentCreate(BaseModel):
    filename: str
    filetype: str
    filepath: str
    word_count: int
    language: str
    content: str
    processed_content: str


class DocumentResponse(BaseModel):
    id: int
    filename: str
    filetype: str
    filepath: str
    word_count: int
    language: str
    uploaded_at: datetime

    model_config = {
        "from_attributes": True
    }