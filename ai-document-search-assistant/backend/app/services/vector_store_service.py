from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy.orm import Session

from app.models.document import Document
from app.services.embedding_service import EmbeddingService
from app.services.tfidf_service import TFIDFService


class VectorStoreService:
    def __init__(self):
        self.tfidf = TFIDFService()
        self.embedding_service = EmbeddingService()

        self.documents = []
        self.embedding_matrix = None
        self.index_built = False

    def rebuild_index(
        self,
        db: Session,
    ) -> None:

        db_documents = (
            db.query(Document)
            .order_by(Document.id)
            .all()
        )

        # Store plain dictionaries instead of SQLAlchemy objects
        self.documents = [
            {
                "id": document.id,
                "filename": document.filename,
                "filetype": document.filetype,
                "word_count": document.word_count,
                "content": document.content,
                "processed_content": document.processed_content,
            }
            for document in db_documents
        ]

        corpus = [
            document["processed_content"]
            for document in self.documents
        ]

        if not corpus:
            self.documents = []
            self.embedding_matrix = None
            self.index_built = False
            return

        # Build TF-IDF index
        self.tfidf.fit(corpus)

        # Build Semantic Embedding index
        self.embedding_matrix = (
            self.embedding_service.encode_documents(
                corpus
            )
        )

        self.index_built = True

    def ensure_index(
        self,
        db: Session,
    ) -> None:
        if not self.index_built:
            self.rebuild_index(db)

    def keyword_search(
        self,
        query: str,
        top_k: int = 5,
    ):

        if not self.index_built:
            return []

        scores = self.tfidf.search(query, top_k)

        results = []

        for index, score in scores:

            document = self.documents[index]

            preview = (
                document["content"][:250] + "..."
                if len(document["content"]) > 250
                else document["content"]
            )

            results.append(
                {
                    "document_id": document["id"],
                    "filename": document["filename"],
                    "filetype": document["filetype"],
                    "word_count": document["word_count"],
                    "preview": preview,
                    "score": round(float(score), 4),
                }
            )

        return results

    def semantic_search(
        self,
        query: str,
        top_k: int = 5,
    ):

        if (
            not self.index_built
            or self.embedding_matrix is None
        ):
            return []

        query_embedding = (
            self.embedding_service.encode_query(query)
        )

        similarities = cosine_similarity(
            [query_embedding],
            self.embedding_matrix,
        )[0]

        ranked = sorted(
            enumerate(similarities),
            key=lambda item: item[1],
            reverse=True,
        )

        results = []

        for index, score in ranked[:top_k]:

            document = self.documents[index]

            preview = (
                document["content"][:250] + "..."
                if len(document["content"]) > 250
                else document["content"]
            )

            results.append(
                {
                    "document_id": document["id"],
                    "filename": document["filename"],
                    "filetype": document["filetype"],
                    "word_count": document["word_count"],
                    "preview": preview,
                    "score": round(float(score), 4),
                }
            )

        return results