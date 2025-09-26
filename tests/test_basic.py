import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_evaluate_rag():
    data = {
        "questions": ["What is the capital of France?"],
        "answers": ["Paris is the capital of France."],
        "contexts": [["France is a country in Europe. Paris is its capital."]]
    }
    response = client.post("/api/v1/evaluate/rag", json=data)
    assert response.status_code == 200
    result = response.json()
    assert "job_id" in result
    assert result["status"] == "pending"

def test_evaluate_agent():
    data = {
        "questions": ["What is 2+2?"],
        "answers": ["2+2 equals 4."],
        "contexts": [["Basic arithmetic: 2+2=4"]]
    }
    response = client.post("/api/v1/evaluate/agent", json=data)
    assert response.status_code == 200
    result = response.json()
    assert "job_id" in result
    assert result["status"] == "pending"



