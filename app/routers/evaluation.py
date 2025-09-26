from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
import uuid
import asyncio
import logging

from app.core.database import get_db
from app.models.database import Job, Result
from app.models.schemas import (
    RAGEvaluationRequest, 
    AgentEvaluationRequest, 
    EvaluationResponse,
    JobResponse
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/evaluate", tags=["evaluation"])


async def run_rag_evaluation(job_id: str, request: RAGEvaluationRequest, db: Session):
    """Background task to run RAG evaluation"""
    try:
        job = db.query(Job).filter(Job.job_id == job_id).first()
        if job:
            job.status = "running"
            db.commit()
        
        # Simulate evaluation (replace with actual RAGAS implementation)
        await asyncio.sleep(2)  # Simulate processing time
        
        # Store mock results
        for i, (question, answer) in enumerate(zip(request.questions, request.answers)):
            context = ' '.join(request.contexts[i]) if i < len(request.contexts) else ""
            
            result = Result(
                job_id=job_id,
                question_id=str(i),
                question=question,
                answer=answer,
                context=context,
                faithfulness_score=0.85 + (i * 0.05),  # Mock score
                answer_relevance_score=0.90 + (i * 0.03),
                retrieval_quality_score=0.80 + (i * 0.04),
                latency_ms=100.0 + (i * 10)
            )
            db.add(result)
        
        # Update job with summary
        if job:
            job.status = "completed"
            job.total_questions = len(request.questions)
            job.accuracy_score = 0.85
            job.average_latency = 120.0
            db.commit()
            
    except Exception as e:
        logger.error(f"RAG evaluation failed for job {job_id}: {str(e)}")
        if job:
            job.status = "failed"
            job.error_message = str(e)
            db.commit()


async def run_agent_evaluation(job_id: str, request: AgentEvaluationRequest, db: Session):
    """Background task to run agent evaluation"""
    try:
        job = db.query(Job).filter(Job.job_id == job_id).first()
        if job:
            job.status = "running"
            db.commit()
        
        # Simulate evaluation (replace with actual DeepEval implementation)
        await asyncio.sleep(3)  # Simulate processing time
        
        # Store mock results
        for i, (question, answer) in enumerate(zip(request.questions, request.answers)):
            context = ' '.join(request.contexts[i]) if request.contexts and i < len(request.contexts) else ""
            
            result = Result(
                job_id=job_id,
                question_id=str(i),
                question=question,
                answer=answer,
                context=context,
                hallucination_score=0.15 + (i * 0.02),  # Mock score
                reasoning_steps_score=0.88 + (i * 0.03),
                latency_ms=150.0 + (i * 15)
            )
            db.add(result)
        
        # Update job with summary
        if job:
            job.status = "completed"
            job.total_questions = len(request.questions)
            job.accuracy_score = 0.88
            job.hallucination_rate = 0.15
            job.average_latency = 165.0
            db.commit()
            
    except Exception as e:
        logger.error(f"Agent evaluation failed for job {job_id}: {str(e)}")
        if job:
            job.status = "failed"
            job.error_message = str(e)
            db.commit()


@router.post("/rag", response_model=EvaluationResponse)
async def evaluate_rag(
    request: RAGEvaluationRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Run RAGAS evaluation for RAG system"""
    try:
        if len(request.questions) != len(request.answers):
            raise HTTPException(status_code=400, detail="Number of questions and answers must match")
        
        if len(request.questions) != len(request.contexts):
            raise HTTPException(status_code=400, detail="Number of questions and contexts must match")
        
        job_id = str(uuid.uuid4())
        job = Job(
            job_id=job_id,
            job_type="rag",
            status="pending",
            input_data={
                "questions": request.questions,
                "answers": request.answers,
                "contexts": request.contexts,
                "ground_truths": request.ground_truths
            }
        )
        db.add(job)
        db.commit()
        
        background_tasks.add_task(run_rag_evaluation, job_id, request, db)
        
        return EvaluationResponse(
            job_id=job_id,
            status="pending",
            message="RAG evaluation started",
            total_questions=len(request.questions),
            estimated_completion_time=f"{len(request.questions) * 2} seconds"
        )
        
    except Exception as e:
        logger.error(f"Failed to start RAG evaluation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/agent", response_model=EvaluationResponse)
async def evaluate_agent(
    request: AgentEvaluationRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Run DeepEval evaluation for agent system"""
    try:
        if len(request.questions) != len(request.answers):
            raise HTTPException(status_code=400, detail="Number of questions and answers must match")
        
        job_id = str(uuid.uuid4())
        job = Job(
            job_id=job_id,
            job_type="agent",
            status="pending",
            input_data={
                "questions": request.questions,
                "answers": request.answers,
                "contexts": request.contexts,
                "reasoning_steps": request.reasoning_steps
            }
        )
        db.add(job)
        db.commit()
        
        background_tasks.add_task(run_agent_evaluation, job_id, request, db)
        
        return EvaluationResponse(
            job_id=job_id,
            status="pending",
            message="Agent evaluation started",
            total_questions=len(request.questions),
            estimated_completion_time=f"{len(request.questions) * 3} seconds"
        )
        
    except Exception as e:
        logger.error(f"Failed to start agent evaluation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))



