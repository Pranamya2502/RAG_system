class EvaluationService:

    @staticmethod
    def calculate(
        retrieved: list[int],
        relevant: list[int],
    ):

        retrieved_set = set(retrieved)
        relevant_set = set(relevant)

        true_positive = len(
            retrieved_set.intersection(
                relevant_set
            )
        )

        precision = (
            true_positive / len(retrieved)
            if retrieved
            else 0
        )

        recall = (
            true_positive / len(relevant)
            if relevant
            else 0
        )

        if precision + recall == 0:
            f1 = 0
        else:
            f1 = (
                2 * precision * recall
            ) / (
                precision + recall
            )

        return {
            "precision_at_k": round(
                precision,
                3,
            ),
            "recall_at_k": round(
                recall,
                3,
            ),
            "f1_score": round(
                f1,
                3,
            ),
        }