from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


class SearchResult(BaseModel):
    document_id: int
    filename: str
    filetype: str
    word_count: int
    preview: str
    score: float


class SearchResponse(BaseModel):
    query: str
    search_type: str
    total_results: int
    response_time_ms: float
    results: list[SearchResult]