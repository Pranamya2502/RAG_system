from sqlalchemy.orm import Session

from app.models.document import Document
from app.services.generation_manager import generator
from app.services.retrieval_service import RetrievalService
from app.utils.timer import Timer


class RAGService:

    @staticmethod
    def query(
        db: Session,
        query: str,
        top_k: int,
        max_context_length: int,
    ):
        timer = Timer()

        retrieval = RetrievalService.hybrid_search(
            db=db,
            query=query,
            top_k=top_k,
        )

        context_parts = []
        context_length = 0
        sources = []

        for result in retrieval["results"]:

            document = db.get(Document, result["document_id"])

            if document is None:
                continue

            text = document.content.strip()

            remaining = max_context_length - context_length

            if remaining <= 0:
                break

            if len(text) > remaining:
                text = text[:remaining]

            context_parts.append(text)
            context_length += len(text)

            sources.append(
                {
                    "document_id": document.id,
                    "filename": document.filename,
                    "score": result["score"],
                }
            )

        context = "\n\n".join(context_parts)

        answer = generator.generate_answer(
            question=query,
            context=context,
        )

        return {
            "query": query,
            "answer": answer,
            "context_length": len(context),
            "response_time_ms": timer.elapsed_ms(),
            "sources": sources,
        }