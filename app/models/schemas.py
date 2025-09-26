from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class RAGEvaluationRequest(BaseModel):
    questions: List[str]
    answers: List[str]
    contexts: List[List[str]]
    ground_truths: Optional[List[str]] = None


class AgentEvaluationRequest(BaseModel):
    questions: List[str]
    answers: List[str]
    contexts: Optional[List[List[str]]] = None
    reasoning_steps: Optional[List[List[str]]] = None


class JobResponse(BaseModel):
    job_id: str
    job_type: str
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    total_questions: int
    accuracy_score: Optional[float] = None
    hallucination_rate: Optional[float] = None
    average_latency: Optional[float] = None
    error_message: Optional[str] = None

    class Config:
        from_attributes = True


class ResultResponse(BaseModel):
    job_id: str
    question_id: str
    question: str
    answer: str
    context: Optional[str] = None
    faithfulness_score: Optional[float] = None
    answer_relevance_score: Optional[float] = None
    retrieval_quality_score: Optional[float] = None
    hallucination_score: Optional[float] = None
    reasoning_steps_score: Optional[float] = None
    latency_ms: Optional[float] = None
    result_metadata: Optional[Dict[str, Any]] = None
    created_at: datetime

    class Config:
        from_attributes = True


class EvaluationResponse(BaseModel):
    job_id: str
    status: str
    message: str
    total_questions: int
    estimated_completion_time: Optional[str] = None



