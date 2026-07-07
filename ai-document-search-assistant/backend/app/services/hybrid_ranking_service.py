from collections import defaultdict


class HybridRankingService:
    @staticmethod
    def combine_scores(
        tfidf_results: list[dict],
        semantic_results: list[dict],
        tfidf_weight: float = 0.4,
        semantic_weight: float = 0.6,
    ) -> list[dict]:

        combined = defaultdict(
            lambda: {
                "document_id": None,
                "filename": "",
                "filetype": "",
                "word_count": 0,
                "preview": "",
                "score": 0.0,
            }
        )

        for result in tfidf_results:
            doc = combined[result["document_id"]]

            doc["document_id"] = result["document_id"]
            doc["filename"] = result["filename"]
            doc["filetype"] = result["filetype"]
            doc["word_count"] = result["word_count"]
            doc["preview"] = result["preview"]
            doc["score"] += result["score"] * tfidf_weight

        for result in semantic_results:
            doc = combined[result["document_id"]]

            doc["document_id"] = result["document_id"]
            doc["filename"] = result["filename"]

            if not doc["filetype"]:
                doc["filetype"] = result["filetype"]
                doc["word_count"] = result["word_count"]
                doc["preview"] = result["preview"]

            doc["score"] += result["score"] * semantic_weight

        return sorted(
            combined.values(),
            key=lambda item: item["score"],
            reverse=True,
        )