import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="GenAI Eval Hub Dashboard",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 GenAI Eval Hub Dashboard")

# API Configuration
API_BASE_URL = "http://localhost:8000/api/v1"

def fetch_jobs():
    try:
        response = requests.get(f"{API_BASE_URL}/results/")
        if response.status_code == 200:
            return response.json()
        return []
    except:
        return []

def main():
    st.header("Evaluation Jobs")
    
    # Fetch and display jobs
    jobs = fetch_jobs()
    
    if jobs:
        df = pd.DataFrame(jobs)
        st.dataframe(df, use_container_width=True)
        
        # Simple metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Jobs", len(df))
        with col2:
            completed = len(df[df['status'] == 'completed'])
            st.metric("Completed", completed)
        with col3:
            if 'accuracy_score' in df.columns:
                avg_acc = df['accuracy_score'].mean()
                st.metric("Avg Accuracy", f"{avg_acc:.2f}" if not pd.isna(avg_acc) else "N/A")
    else:
        st.info("No jobs found. Start an evaluation to see results here.")
    
    st.header("API Documentation")
    st.markdown("""
    ### Available Endpoints:
    - `POST /api/v1/evaluate/rag` - Evaluate RAG systems
    - `POST /api/v1/evaluate/agent` - Evaluate agent systems  
    - `GET /api/v1/results/{job_id}` - Get job results
    - `GET /api/v1/results/{job_id}/csv` - Export results to CSV
    
    Visit http://localhost:8000/docs for interactive API documentation.
    """)

if __name__ == "__main__":
    main()



