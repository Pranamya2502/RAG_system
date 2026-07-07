from sentence_transformers import SentenceTransformer


class EmbeddingService:
    def __init__(self) -> None:
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def encode_documents(self, documents: list[str]):
        return self.model.encode(
            documents,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

    def encode_query(self, query: str):
        return self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )
