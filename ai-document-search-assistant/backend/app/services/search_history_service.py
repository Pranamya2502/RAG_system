from sqlalchemy.orm import Session

from app.models.search_history import SearchHistory


class SearchHistoryService:

    @staticmethod
    def log_search(
        db: Session,
        query: str,
        search_type: str,
        response_time_ms: float,
        results_count: int,
    ) -> None:

        history = SearchHistory(
            query=query,
            search_type=search_type,
            response_time_ms=response_time_ms,
            results_count=results_count,
        )

        db.add(history)
        db.commit()