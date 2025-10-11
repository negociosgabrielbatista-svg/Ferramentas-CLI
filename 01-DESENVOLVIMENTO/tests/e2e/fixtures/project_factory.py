from pathlib import Path
import os

def create_fake_rag_project(path: Path):
    """Cria um projeto fake de RAG (Retrieval Augmented Generation)."""
    path.mkdir(parents=True, exist_ok=True)
    (path / "requirements.txt").write_text("langchain\nchromadb\nopenai")
    (path / "main.py").write_text("""
from langchain.llms import OpenAI
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

def run_rag():
    llm = OpenAI()
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma(embedding_function=embeddings)
    print(\"RAG project running\")

if __name__ == \"__main__\":
    run_rag()
""")
    (path / "data").mkdir(exist_ok=True)
    (path / "data" / "docs.txt").write_text("This is a document for RAG.")

def create_fake_fullstack_project(path: Path):
    """Cria um projeto fake Full-Stack (FastAPI + React)."""
    path.mkdir(parents=True, exist_ok=True)
    
    # Backend (FastAPI)
    (path / "backend").mkdir(exist_ok=True)
    (path / "backend" / "requirements.txt").write_text("fastapi\nuvicorn")
    (path / "backend" / "main.py").write_text("""
from fastapi import FastAPI

app = FastAPI()

@app.get(\"/api/hello\")
async def read_root():
    return {\"message\": \"Hello from FastAPI backend\"}

if __name__ == \"__main__\":
    import uvicorn
    uvicorn.run(app, host=\"0.0.0.0\", port=8000)
""")

    # Frontend (React)
    (path / "frontend").mkdir(exist_ok=True)
    (path / "frontend" / "package.json").write_text("""
{
  \"name\": \"frontend\",
  \"version\": \"0.1.0\",
  \"private\": true,
  \"dependencies\": {
    \"react\": \"^18.2.0\",
    \"react-dom\": \"^18.2.0\",
    \"vite\": \"^5.0.0\"
  },
  \"scripts\": {
    \"dev\": \"vite\",
    \"build\": \"vite build\"
  }
}
""")
    (path / "frontend" / "src").mkdir(exist_ok=True)
    (path / "frontend" / "src" / "App.js").write_text("""
import React from 'react';

function App() {
  return (
    <div className=\"App\">
      <header className=\"App-header\">
        <p>Hello from React frontend!</p>
      </header>
    </div>
  );
}

export default App;
""")

def create_fake_data_pipeline_project(path: Path):
    """Cria um projeto fake de Data Pipeline (Pandas, Numpy)."""
    path.mkdir(parents=True, exist_ok=True)
    (path / "requirements.txt").write_text("pandas\nnumpy")
    (path / "etl_script.py").write_text("""
import pandas as pd
import numpy as np

def run_etl():
    data = {'col1': [1, 2, 3], 'col2': [4, 5, 6]}
    df = pd.DataFrame(data)
    df['col3'] = df['col1'] * np.random.rand(len(df))
    df.to_csv("processed_data.csv", index=False)
    print(\"ETL pipeline finished, processed_data.csv created.\")

if __name__ == \"__main__\":
    run_etl()
""")
    (path / "data_raw").mkdir(exist_ok=True)
    (path / "data_raw" / "input.csv").write_text("col1,col2\n1,4\n2,5\n3,6")