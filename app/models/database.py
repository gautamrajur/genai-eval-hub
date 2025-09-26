from sqlalchemy import Column, Integer, String, DateTime, Float, Text, JSON
from sqlalchemy.sql import func
from app.core.database import Base


class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(String, unique=True, index=True, nullable=False)
    job_type = Column(String, nullable=False)
    status = Column(String, default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    input_data = Column(JSON, nullable=True)
    total_questions = Column(Integer, default=0)
    accuracy_score = Column(Float, nullable=True)
    hallucination_rate = Column(Float, nullable=True)
    average_latency = Column(Float, nullable=True)
    error_message = Column(Text, nullable=True)


class Result(Base):
    __tablename__ = "results"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(String, index=True, nullable=False)
    question_id = Column(String, nullable=False)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    context = Column(Text, nullable=True)
    faithfulness_score = Column(Float, nullable=True)
    answer_relevance_score = Column(Float, nullable=True)
    retrieval_quality_score = Column(Float, nullable=True)
    hallucination_score = Column(Float, nullable=True)
    reasoning_steps_score = Column(Float, nullable=True)
    latency_ms = Column(Float, nullable=True)
    result_metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())



