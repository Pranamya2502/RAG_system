import re

from sqlalchemy.orm import Session

from app.models.document import Document
from app.services.generation_manager import generator
from app.services.retrieval_service import RetrievalService
from app.utils.timer import Timer


class RAGService:

    @staticmethod
    def _split_into_paragraphs(text: str) -> list[str]:
        """
        Split document into meaningful paragraphs.
        Falls back to sentence groups if paragraph breaks don't exist.
        """

        paragraphs = [
            paragraph.strip()
            for paragraph in re.split(r"\n\s*\n", text)
            if paragraph.strip()
        ]

        if len(paragraphs) <= 1:

            sentences = re.split(r"(?<=[.!?])\s+", text)

            paragraphs = []

            current = ""

            for sentence in sentences:

                if len(current) + len(sentence) < 700:
                    current += " " + sentence
                else:
                    paragraphs.append(current.strip())
                    current = sentence

            if current:
                paragraphs.append(current.strip())

        return paragraphs

    @staticmethod
    def _paragraph_score(
        paragraph: str,
        query: str,
    ) -> int:

        paragraph = paragraph.lower()

        query_words = [
            word.lower()
            for word in re.findall(r"\w+", query)
            if len(word) > 2
        ]

        score = 0

        for word in query_words:

            score += paragraph.count(word)

        return score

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

        paragraph_candidates = []

        sources = []

        for result in retrieval["results"]:

            document = db.get(
                Document,
                result["document_id"],
            )

            if document is None:
                continue

            paragraphs = RAGService._split_into_paragraphs(
                document.content
            )

            for paragraph in paragraphs:

                score = RAGService._paragraph_score(
                    paragraph,
                    query,
                )

                if score > 0:

                    paragraph_candidates.append(
                        (
                            score,
                            paragraph,
                            document.filename,
                            document.id,
                            result["score"],
                        )
                    )

        paragraph_candidates.sort(
            key=lambda x: x[0],
            reverse=True,
        )

        context_parts = []

        context_length = 0

        used_documents = set()

        for score, paragraph, filename, doc_id, retrieval_score in paragraph_candidates:

            if context_length >= max_context_length:
                break

            remaining = max_context_length - context_length

            if len(paragraph) > remaining:
                paragraph = paragraph[:remaining]

            context_parts.append(paragraph)

            context_length += len(paragraph)

            if doc_id not in used_documents:

                used_documents.add(doc_id)

                sources.append(
                    {
                        "document_id": doc_id,
                        "filename": filename,
                        "score": retrieval_score,
                    }
                )

            if len(context_parts) >= 3:
                break

        context = "\n\n".join(context_parts)

        if not context.strip():

            return {
                "query": query,
                "answer": (
                    "No relevant information was found in the uploaded documents."
                ),
                "context_length": 0,
                "response_time_ms": timer.elapsed_ms(),
                "sources": [],
            }

        answer = generator.generate_answer(
            question=query,
            context=context,
        )

        if len(answer.strip()) < 10:

            answer = context_parts[0]

        return {
            "query": query,
            "answer": answer,
            "context_length": len(context),
            "response_time_ms": timer.elapsed_ms(),
            "sources": sources,
        }