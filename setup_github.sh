#!/bin/bash

echo "🚀 GenAI Eval Hub - GitHub Setup Script"
echo "========================================"

echo ""
echo "📋 To complete the GitHub setup, please follow these steps:"
echo ""
echo "1. Go to https://github.com/new"
echo "2. Repository name: genai-eval-hub"
echo "3. Description: A comprehensive evaluation hub for GenAI systems using RAGAS and DeepEval metrics"
echo "4. Make it public"
echo "5. Don't initialize with README (we already have one)"
echo "6. Click 'Create repository'"
echo ""
echo "7. After creating the repository, run this command:"
echo "   git push -u origin main"
echo ""

echo "🧪 Testing the project setup..."
echo "==============================="

# Test if we can import the main modules
echo "Testing Python imports..."
python3 -c "
try:
    from app.main import app
    from app.core.config import settings
    from app.core.database import Base, engine
    from app.models.database import Job, Result
    print('✅ All imports successful')
except ImportError as e:
    print(f'❌ Import error: {e}')
    exit(1)
"

echo ""
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    echo "Please run: pip install -r requirements.txt"
fi

echo ""
echo "🔧 Project Structure:"
echo "===================="
echo "genai-eval-hub/"
echo "├── app/"
echo "│   ├── core/           # Configuration and database"
echo "│   ├── models/         # SQLAlchemy models and Pydantic schemas"
echo "│   ├── routers/        # FastAPI route handlers"
echo "│   └── main.py         # FastAPI application"
echo "├── dashboard/"
echo "│   └── dashboard.py    # Streamlit dashboard"
echo "├── tests/              # Unit tests"
echo "├── docker-compose.yml # Docker configuration"
echo "├── Dockerfile         # Docker configuration"
echo "├── requirements.txt   # Python dependencies"
echo "└── README.md          # Project documentation"
echo ""

echo "🎯 Quick Start Commands:"
echo "======================="
echo ""
echo "Option 1: Direct Python"
echo "  Terminal 1: uvicorn app.main:app --reload --port 8000"
echo "  Terminal 2: streamlit run dashboard/dashboard.py --server.port 8501"
echo ""
echo "Option 2: Docker"
echo "  docker-compose up --build"
echo ""
echo "🌐 Access Points:"
echo "  Backend API: http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo "  Dashboard: http://localhost:8501"
echo ""

echo "✨ Project setup complete! Follow the GitHub steps above to push to GitHub."
