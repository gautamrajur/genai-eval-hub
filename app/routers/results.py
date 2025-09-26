from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import List
import csv
import io
import logging

from app.core.database import get_db
from app.models.database import Job, Result
from app.models.schemas import JobResponse, ResultResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/results", tags=["results"])


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: str, db: Session = Depends(get_db)):
    """Get job details by job_id"""
    job = db.query(Job).filter(Job.job_id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return JobResponse.from_orm(job)


@router.get("/{job_id}/details", response_model=List[ResultResponse])
async def get_job_details(job_id: str, db: Session = Depends(get_db)):
    """Get detailed results for a job"""
    job = db.query(Job).filter(Job.job_id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    results = db.query(Result).filter(Result.job_id == job_id).all()
    return [ResultResponse.from_orm(result) for result in results]


@router.get("/{job_id}/csv")
async def export_job_csv(job_id: str, db: Session = Depends(get_db)):
    """Export job results to CSV"""
    job = db.query(Job).filter(Job.job_id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    results = db.query(Result).filter(Result.job_id == job_id).all()
    
    if not results:
        raise HTTPException(status_code=404, detail="No results found for this job")
    
    output = io.StringIO()
    writer = csv.writer(output)
    
    headers = [
        "question_id", "question", "answer", "context",
        "faithfulness_score", "answer_relevance_score", "retrieval_quality_score",
        "hallucination_score", "reasoning_steps_score", "latency_ms"
    ]
    writer.writerow(headers)
    
    for result in results:
        row = [
            result.question_id,
            result.question,
            result.answer,
            result.context or "",
            result.faithfulness_score or "",
            result.answer_relevance_score or "",
            result.retrieval_quality_score or "",
            result.hallucination_score or "",
            result.reasoning_steps_score or "",
            result.latency_ms or ""
        ]
        writer.writerow(row)
    
    output.seek(0)
    
    return StreamingResponse(
        io.BytesIO(output.getvalue().encode('utf-8')),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=job_{job_id}_results.csv"}
    )


@router.get("/", response_model=List[JobResponse])
async def list_jobs(
    skip: int = 0,
    limit: int = 100,
    job_type: str = None,
    status: str = None,
    db: Session = Depends(get_db)
):
    """List all jobs with optional filtering"""
    query = db.query(Job)
    
    if job_type:
        query = query.filter(Job.job_type == job_type)
    
    if status:
        query = query.filter(Job.status == status)
    
    jobs = query.offset(skip).limit(limit).all()
    return [JobResponse.from_orm(job) for job in jobs]



