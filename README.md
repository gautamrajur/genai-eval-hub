# GenAI Eval Hub

A comprehensive evaluation hub for GenAI systems using RAGAS and DeepEval metrics.

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the backend:
```bash
uvicorn app.main:app --reload --port 8000
```

3. Run the dashboard:
```bash
streamlit run dashboard/dashboard.py --server.port 8501
```

## Features

- FastAPI backend with evaluation endpoints
- Streamlit dashboard for visualization
- SQLite database for storing results
- Docker support
- Comprehensive testing

## API Endpoints

- `POST /api/v1/evaluate/rag` - Evaluate RAG systems
- `POST /api/v1/evaluate/agent` - Evaluate agent systems
- `GET /api/v1/results/{job_id}` - Get job results
- `GET /api/v1/results/{job_id}/csv` - Export results to CSV

## License

MIT License



