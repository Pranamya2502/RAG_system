from pydantic import BaseModel


class SearchTypeCount(BaseModel):
    search_type: str
    count: int


class AnalyticsResponse(BaseModel):
    total_documents: int
    total_searches: int
    average_response_time_ms: float
    search_types: list[SearchTypeCount]
    recent_queries: list[str]