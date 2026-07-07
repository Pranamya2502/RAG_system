from sqlalchemy.orm import Session

from app.services.hybrid_ranking_service import HybridRankingService
from app.services.index_manager import vector_store
from app.services.search_history_service import SearchHistoryService
from app.utils.timer import Timer


class RetrievalService:

    @staticmethod
    def tfidf_search(
        db: Session,
        query: str,
        top_k: int,
    ):
        timer = Timer()

        # Ensure index is available
        vector_store.ensure_index(db)

        results = vector_store.keyword_search(
            query=query,
            top_k=top_k,
        )

        response = {
            "query": query,
            "search_type": "TF-IDF",
            "total_results": len(results),
            "response_time_ms": timer.elapsed_ms(),
            "results": results,
        }

        SearchHistoryService.log_search(
            db=db,
            query=query,
            search_type=response["search_type"],
            response_time_ms=response["response_time_ms"],
            results_count=response["total_results"],
        )

        return response

    @staticmethod
    def semantic_search(
        db: Session,
        query: str,
        top_k: int,
    ):
        timer = Timer()

        # Ensure index is available
        vector_store.ensure_index(db)

        results = vector_store.semantic_search(
            query=query,
            top_k=top_k,
        )

        response = {
            "query": query,
            "search_type": "Semantic",
            "total_results": len(results),
            "response_time_ms": timer.elapsed_ms(),
            "results": results,
        }

        SearchHistoryService.log_search(
            db=db,
            query=query,
            search_type=response["search_type"],
            response_time_ms=response["response_time_ms"],
            results_count=response["total_results"],
        )

        return response

    @staticmethod
    def hybrid_search(
        db: Session,
        query: str,
        top_k: int,
    ):
        timer = Timer()

        # Ensure index is available
        vector_store.ensure_index(db)

        tfidf_results = vector_store.keyword_search(
            query=query,
            top_k=top_k,
        )

        semantic_results = vector_store.semantic_search(
            query=query,
            top_k=top_k,
        )

        results = HybridRankingService.combine_scores(
            tfidf_results=tfidf_results,
            semantic_results=semantic_results,
        )[:top_k]

        response = {
            "query": query,
            "search_type": "Hybrid",
            "total_results": len(results),
            "response_time_ms": timer.elapsed_ms(),
            "results": results,
        }

        SearchHistoryService.log_search(
            db=db,
            query=query,
            search_type=response["search_type"],
            response_time_ms=response["response_time_ms"],
            results_count=response["total_results"],
        )

        return response