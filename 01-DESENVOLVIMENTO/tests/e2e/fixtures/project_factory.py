"""
Factories para criar projetos fake para testes E2E.
"""

from pathlib import Path
from typing import Dict, Any


def create_fake_rag_project(base_path: Path) -> Dict[str, Any]:
    """
    Cria um projeto RAG fake com estrutura realista.

    Args:
        base_path: Diretório base onde criar o projeto

    Returns:
        Dicionário com metadados do projeto criado
    """
    project_path = base_path / "fake_rag_project"
    project_path.mkdir(parents=True, exist_ok=True)

    # requirements.txt
    requirements = """langchain==0.1.0
chromadb==0.4.22
openai==1.12.0
python-dotenv==1.0.0
pydantic==2.5.0
"""
    (project_path / "requirements.txt").write_text(requirements)

    # src/main.py
    src_dir = project_path / "src"
    src_dir.mkdir(exist_ok=True)

    main_code = """from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI

def setup_rag_system():
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma(embedding_function=embeddings)

    qa_chain = RetrievalQA.from_chain_type(
        llm=OpenAI(),
        retriever=vectorstore.as_retriever()
    )

    return qa_chain

if __name__ == "__main__":
    rag = setup_rag_system()
    print("RAG system initialized")
"""
    (src_dir / "main.py").write_text(main_code)

    # src/vector_store.py
    vector_code = """from chromadb import Client
from chromadb.config import Settings

class VectorStoreManager:
    def __init__(self):
        self.client = Client(Settings())
        self.collection = self.client.create_collection("documents")

    def add_documents(self, documents):
        self.collection.add(documents=documents)
"""
    (src_dir / "vector_store.py").write_text(vector_code)

    # .env.example
    env_example = """OPENAI_API_KEY=your-api-key-here
CHROMA_DB_PATH=./data/chroma
"""
    (project_path / ".env.example").write_text(env_example)

    # README.md
    readme = """# RAG System

Sistema de Retrieval-Augmented Generation usando LangChain e ChromaDB.

## Setup
pip install -r requirements.txt
cp .env.example .env
"""
    (project_path / "README.md").write_text(readme)

    return {
        "path": project_path,
        "tipo_esperado": "rag-system",
        "linguagens": ["Python"],
        "frameworks": ["langchain", "chromadb"],
        "complexidade_minima": "Medio"
    }


def create_fake_fullstack_project(base_path: Path) -> Dict[str, Any]:
    """
    Cria um projeto Full-Stack fake (FastAPI + React).

    Args:
        base_path: Diretório base onde criar o projeto

    Returns:
        Dicionário com metadados do projeto criado
    """
    project_path = base_path / "fake_fullstack_project"
    project_path.mkdir(parents=True, exist_ok=True)

    # Backend: requirements.txt
    backend_dir = project_path / "backend"
    backend_dir.mkdir(exist_ok=True)

    requirements = """fastapi==0.109.0
uvicorn==0.27.0
sqlalchemy==2.0.25
pydantic==2.5.0
python-jose==3.3.0
"""
    (backend_dir / "requirements.txt").write_text(requirements)

    # Backend: main.py
    main_code = """from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/items")
def get_items():
    return {"items": []}
"""
    (backend_dir / "main.py").write_text(main_code)

    # Frontend: package.json
    frontend_dir = project_path / "frontend"
    frontend_dir.mkdir(exist_ok=True)

    package_json = """{
  "name": "frontend",
  "version": "1.0.0",
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "vite": "^5.0.0",
    "axios": "^1.6.0"
  },
  "scripts": {
    "dev": "vite",
    "build": "vite build"
  }
}
"""
    (frontend_dir / "package.json").write_text(package_json)

    # Frontend: src/App.jsx
    src_dir = frontend_dir / "src"
    src_dir.mkdir(exist_ok=True)

    app_code = """import React, { useState, useEffect } from 'react';
import axios from 'axios';

function App() {
  const [items, setItems] = useState([]);

  useEffect(() => {
    axios.get('/api/items')
      .then(res => setItems(res.data.items))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="App">
      <h1>Full-Stack App</h1>
      <ul>
        {items.map(item => <li key={item.id}>{item.name}</li>)}
      </ul>
    </div>
  );
}

export default App;
"""
    (src_dir / "App.jsx").write_text(app_code)

    # README.md
    readme = """# Full-Stack Application

FastAPI backend + React frontend.

## Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

## Frontend
cd frontend
npm install
npm run dev
"""
    (project_path / "README.md").write_text(readme)

    return {
        "path": project_path,
        "tipo_esperado": "full-stack",
        "linguagens": ["Python", "JavaScript"],
        "frameworks": ["fastapi", "react", "vite"],
        "complexidade_minima": "Medio"
    }


def create_fake_data_pipeline_project(base_path: Path) -> Dict[str, Any]:
    """
    Cria um projeto de Data Pipeline fake.

    Args:
        base_path: Diretório base onde criar o projeto

    Returns:
        Dicionário com metadados do projeto criado
    """
    project_path = base_path / "fake_data_pipeline"
    project_path.mkdir(parents=True, exist_ok=True)

    # requirements.txt
    requirements = """pandas==2.1.4
numpy==1.26.3
sqlalchemy==2.0.25
apache-airflow==2.8.0
pytest==7.4.3
"""
    (project_path / "requirements.txt").write_text(requirements)

    # src/etl.py
    src_dir = project_path / "src"
    src_dir.mkdir(exist_ok=True)

    etl_code = """import pandas as pd
import numpy as np
from sqlalchemy import create_engine

class ETLPipeline:
    def __init__(self, db_url: str):
        self.engine = create_engine(db_url)

    def extract(self, source_path: str) -> pd.DataFrame:
        return pd.read_csv(source_path)

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        df['processed'] = True
        df['timestamp'] = pd.Timestamp.now()
        return df.dropna()

    def load(self, df: pd.DataFrame, table_name: str):
        df.to_sql(table_name, self.engine, if_exists='append')
"""
    (src_dir / "etl.py").write_text(etl_code)

    # src/data_validator.py
    validator_code = """import pandas as pd

def validate_dataframe(df: pd.DataFrame) -> bool:
    if df.empty:
        return False
    if df.isnull().all().any():
        return False
    return True
"""
    (src_dir / "data_validator.py").write_text(validator_code)

    # README.md
    readme = """# Data Pipeline

ETL pipeline usando Pandas, NumPy e SQLAlchemy.

## Setup
pip install -r requirements.txt
python src/etl.py
"""
    (project_path / "README.md").write_text(readme)

    return {
        "path": project_path,
        "tipo_esperado": "data-pipeline",
        "linguagens": ["Python"],
        "frameworks": ["pandas", "numpy"],
        "complexidade_minima": "Simples"
    }


def cleanup_fake_project(project_path: Path):
    """
    Remove um projeto fake criado para testes.

    Args:
        project_path: Caminho do projeto a ser removido
    """
    import shutil
    if project_path.exists():
        shutil.rmtree(project_path)
