from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.search_history import SearchHistory


class AnalyticsService:

    @staticmethod
    def get_dashboard_data(db: Session):

        total_documents = db.query(Document).count()

        total_searches = db.query(SearchHistory).count()

        average_response_time = (
            db.query(
                func.avg(SearchHistory.response_time_ms)
            ).scalar()
            or 0
        )

        average_results = (
            db.query(
                func.avg(SearchHistory.results_count)
            ).scalar()
            or 0
        )

        search_types = (
            db.query(
                SearchHistory.search_type,
                func.count(SearchHistory.id).label("count"),
            )
            .group_by(SearchHistory.search_type)
            .all()
        )

        recent_queries = (
            db.query(SearchHistory.query)
            .order_by(SearchHistory.searched_at.desc())
            .limit(10)
            .all()
        )

        most_used_search = (
            max(search_types, key=lambda x: x[1])[0]
            if search_types
            else "N/A"
        )

        return {
            "total_documents": total_documents,
            "total_searches": total_searches,
            "average_response_time_ms": round(
                average_response_time,
                2,
            ),
            "average_results": round(
                average_results,
                2,
            ),
            "most_used_search": most_used_search,
            "search_types": [
                {
                    "search_type": row[0],
                    "count": row[1],
                }
                for row in search_types
            ],
            "recent_queries": [
                row[0]
                for row in recent_queries
            ],
        }