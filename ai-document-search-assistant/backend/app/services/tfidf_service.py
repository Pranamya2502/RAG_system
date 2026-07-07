from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TFIDFService:
    def __init__(self) -> None:
        self.vectorizer = TfidfVectorizer()
        self.document_matrix = None

    def fit(self, documents: list[str]) -> None:
        self.document_matrix = self.vectorizer.fit_transform(documents)

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[tuple[int, float]]:

        if self.document_matrix is None:
            return []

        query_vector = self.vectorizer.transform([query])

        similarities = cosine_similarity(
            query_vector,
            self.document_matrix,
        )[0]

        ranked_results = sorted(
            enumerate(similarities),
            key=lambda item: item[1],
            reverse=True,
        )

        return ranked_results[:top_k]