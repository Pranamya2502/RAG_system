from pydantic import BaseModel


class EvaluationRequest(BaseModel):
    retrieved: list[int]
    relevant: list[int]


class EvaluationResponse(BaseModel):
    precision_at_k: float
    recall_at_k: float
    f1_score: float