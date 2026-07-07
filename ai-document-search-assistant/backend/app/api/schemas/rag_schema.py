from pydantic import BaseModel


class RAGRequest(BaseModel):
    query: str
    top_k: int = 3
    max_context_length: int = 3000


class SourceDocument(BaseModel):
    document_id: int
    filename: str
    score: float


class RAGResponse(BaseModel):
    query: str
    answer: str
    context_length: int
    response_time_ms: float
    sources: list[SourceDocument]