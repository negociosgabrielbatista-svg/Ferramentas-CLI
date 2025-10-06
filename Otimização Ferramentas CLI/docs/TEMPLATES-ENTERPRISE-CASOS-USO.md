# TEMPLATES E CASOS DE USO ENTERPRISE

## 🎯 OBJETIVO
Este arquivo contém templates prontos e casos de uso reais para projetos enterprise com Claude Code e Gemini CLI.

## 🏗️ TEMPLATE: SISTEMA RAG ENTERPRISE

### Estrutura do Projeto:
```
rag_enterprise/
├── app/
│   ├── api/
│   │   ├── endpoints/
│   │   ├── models/
│   │   └── dependencies/
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── database.py
│   ├── services/
│   │   ├── document_processor.py
│   │   ├── vector_store.py
│   │   └── llm_service.py
│   └── utils/
├── data/
├── tests/
├── docker/
└── docs/
```

### FastAPI + ChromaDB + LangChain:
```python
# app/main.py
from fastapi import FastAPI, HTTPException, Depends
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
import chromadb
from pydantic import BaseModel, Field
import logging

app = FastAPI(
    title="Enterprise RAG System",
    description="Sistema RAG para processamento de documentos empresariais",
    version="1.0.0"
)

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Modelos Pydantic
class DocumentInput(BaseModel):
    content: str = Field(..., min_length=10, max_length=50000)
    metadata: dict = Field(default_factory=dict)
    
class QueryInput(BaseModel):
    query: str = Field(..., min_length=3, max_length=500)
    top_k: int = Field(default=5, ge=1, le=20)

class QueryResponse(BaseModel):
    answer: str
    sources: list
    confidence: float

# Serviços
class RAGService:
    def __init__(self):
        self.chroma_client = chromadb.PersistentClient(path="./data/chromadb")
        self.collection = self.chroma_client.get_or_create_collection("documents")
        self.embeddings = OpenAIEmbeddings()
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
    
    def ingest_document(self, doc: DocumentInput) -> dict:
        try:
            # Dividir documento em chunks
            chunks = self.text_splitter.split_text(doc.content)
            
            # Gerar embeddings
            embeddings = self.embeddings.embed_documents(chunks)
            
            # Armazenar no ChromaDB
            ids = [f"chunk_{i}" for i in range(len(chunks))]
            self.collection.add(
                documents=chunks,
                embeddings=embeddings,
                ids=ids,
                metadatas=[doc.metadata] * len(chunks)
            )
            
            return {"status": "success", "chunks_created": len(chunks)}
            
        except Exception as e:
            logger.error(f"Erro ao processar documento: {str(e)}")
            raise HTTPException(status_code=500, detail=str(e))
    
    def query_documents(self, query: QueryInput) -> QueryResponse:
        try:
            # Buscar documentos similares
            results = self.collection.query(
                query_texts=[query.query],
                n_results=query.top_k
            )
            
            # Processar resultados
            context = "\n".join(results['documents'][0])
            
            # Gerar resposta (simplificado)
            answer = f"Baseado nos documentos: {context[:500]}..."
            
            return QueryResponse(
                answer=answer,
                sources=results['documents'][0],
                confidence=0.85
            )
            
        except Exception as e:
            logger.error(f"Erro na consulta: {str(e)}")
            raise HTTPException(status_code=500, detail=str(e))

# Instância do serviço
rag_service = RAGService()

# Endpoints
@app.post("/ingest", response_model=dict)
async def ingest_document(doc: DocumentInput):
    return rag_service.ingest_document(doc)

@app.post("/query", response_model=QueryResponse)
async def query_documents(query: QueryInput):
    return rag_service.query_documents(query)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

## 🚀 TEMPLATE: PIPELINE DE DADOS

### Processamento com Pandas + Pydantic:
```python
# data_pipeline.py
import pandas as pd
from pydantic import BaseModel, ValidationError, Field
from typing import List, Optional
import logging
from pathlib import Path

# Modelos de validação
class DataRecord(BaseModel):
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    age: int = Field(..., ge=0, le=150)
    salary: Optional[float] = Field(None, ge=0)
    
class DataProcessor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def load_data(self, file_path: Path) -> pd.DataFrame:
        """Carrega dados de arquivo Excel/CSV"""
        try:
            if file_path.suffix.lower() == '.xlsx':
                df = pd.read_excel(file_path)
            elif file_path.suffix.lower() == '.csv':
                df = pd.read_csv(file_path)
            else:
                raise ValueError("Formato não suportado")
                
            self.logger.info(f"Dados carregados: {len(df)} registros")
            return df
            
        except Exception as e:
            self.logger.error(f"Erro ao carregar dados: {str(e)}")
            raise
    
    def validate_data(self, df: pd.DataFrame) -> tuple[List[DataRecord], List[dict]]:
        """Valida dados usando Pydantic"""
        valid_records = []
        errors = []
        
        for idx, row in df.iterrows():
            try:
                record = DataRecord(**row.to_dict())
                valid_records.append(record)
            except ValidationError as e:
                errors.append({
                    "row": idx,
                    "errors": e.errors()
                })
        
        self.logger.info(f"Validação concluída: {len(valid_records)} válidos, {len(errors)} erros")
        return valid_records, errors
    
    def process_data(self, records: List[DataRecord]) -> pd.DataFrame:
        """Processa e transforma dados"""
        # Converter para DataFrame
        df = pd.DataFrame([record.dict() for record in records])
        
        # Transformações
        df['salary_category'] = pd.cut(
            df['salary'], 
            bins=[0, 30000, 60000, 100000, float('inf')],
            labels=['Baixo', 'Médio', 'Alto', 'Executivo']
        )
        
        # Estatísticas
        stats = {
            'total_records': len(df),
            'avg_age': df['age'].mean(),
            'avg_salary': df['salary'].mean(),
            'salary_distribution': df['salary_category'].value_counts().to_dict()
        }
        
        self.logger.info(f"Processamento concluído: {stats}")
        return df
    
    def export_results(self, df: pd.DataFrame, output_path: Path):
        """Exporta resultados processados"""
        if output_path.suffix.lower() == '.xlsx':
            df.to_excel(output_path, index=False)
        else:
            df.to_csv(output_path, index=False)
        
        self.logger.info(f"Resultados exportados para: {output_path}")

# Uso do pipeline
if __name__ == "__main__":
    processor = DataProcessor()
    
    # Carregar e processar dados
    df = processor.load_data(Path("input.xlsx"))
    valid_records, errors = processor.validate_data(df)
    processed_df = processor.process_data(valid_records)
    processor.export_results(processed_df, Path("output.xlsx"))
```

## 📱 TEMPLATE: DASHBOARD STREAMLIT

### Analytics Dashboard:
```python
# dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import chromadb
from pydantic import BaseModel

st.set_page_config(
    page_title="Enterprise Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Classe para métricas
class DashboardMetrics(BaseModel):
    total_documents: int
    total_queries: int
    avg_response_time: float
    success_rate: float

@st.cache_data
def load_data():
    """Carrega dados do sistema"""
    # Simulação de dados reais
    data = {
        'date': pd.date_range('2024-01-01', periods=30, freq='D'),
        'queries': [50 + i*2 + np.random.randint(-10, 10) for i in range(30)],
        'documents': [100 + i*5 + np.random.randint(-5, 15) for i in range(30)],
        'response_time': [1.2 + np.random.random()*0.8 for _ in range(30)],
        'success_rate': [95 + np.random.randint(-5, 5) for _ in range(30)]
    }
    return pd.DataFrame(data)

def main():
    st.title("🚀 Enterprise RAG Analytics")
    st.markdown("---")
    
    # Sidebar
    st.sidebar.title("Filtros")
    date_range = st.sidebar.date_input(
        "Período de análise",
        value=(datetime.now() - timedelta(days=30), datetime.now()),
        max_value=datetime.now()
    )
    
    # Cargar datos
    df = load_data()
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total de Consultas",
            f"{df['queries'].sum():,}",
            delta=f"{df['queries'].iloc[-1] - df['queries'].iloc[-2]:+d}"
        )
    
    with col2:
        st.metric(
            "Documentos Processados",
            f"{df['documents'].sum():,}",
            delta=f"{df['documents'].iloc[-1] - df['documents'].iloc[-2]:+d}"
        )
    
    with col3:
        st.metric(
            "Tempo Médio Resposta",
            f"{df['response_time'].mean():.2f}s",
            delta=f"{df['response_time'].iloc[-1] - df['response_time'].mean():+.2f}s"
        )
    
    with col4:
        st.metric(
            "Taxa de Sucesso",
            f"{df['success_rate'].mean():.1f}%",
            delta=f"{df['success_rate'].iloc[-1] - df['success_rate'].mean():+.1f}%"
        )
    
    st.markdown("---")
    
    # Gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.line(
            df, x='date', y='queries',
            title="Consultas por Dia",
            labels={'queries': 'Número de Consultas', 'date': 'Data'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar(
            df, x='date', y='documents',
            title="Documentos Processados",
            labels={'documents': 'Documentos', 'date': 'Data'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Performance metrics
    st.subheader("📈 Métricas de Performance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df['date'],
            y=df['response_time'],
            mode='lines+markers',
            name='Tempo de Resposta'
        ))
        fig.update_layout(title="Tempo de Resposta ao Longo do Tempo")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.area(
            df, x='date', y='success_rate',
            title="Taxa de Sucesso (%)",
            range_y=[90, 100]
        )
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
```

## 🐳 TEMPLATE: CONTAINERIZAÇÃO

### Docker Compose para Stack Completa:
```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - DATABASE_URL=postgresql://user:pass@postgres:5432/rag_db
      - REDIS_URL=redis://redis:6379
    depends_on:
      - postgres
      - redis
      - chromadb
    volumes:
      - ./data:/app/data

  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: rag_db
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  chromadb:
    image: chromadb/chroma:latest
    ports:
      - "8001:8000"
    volumes:
      - chromadb_data:/chroma/chroma

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf

volumes:
  postgres_data:
  chromadb_data:
```

### Dockerfile Otimizado:
```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements primeiro (cache layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar aplicação
COPY . .

# Criar usuário não-root
RUN adduser --disabled-password --gecos '' appuser
RUN chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🧪 TEMPLATE: TESTES AUTOMÁTICOS

### Pytest com FastAPI:
```python
# tests/test_rag_service.py
import pytest
from fastapi.testclient import TestClient
from app.main import app, rag_service
from app.models import DocumentInput, QueryInput

client = TestClient(app)

@pytest.fixture
def sample_document():
    return DocumentInput(
        content="Este é um documento de teste para o sistema RAG.",
        metadata={"source": "test", "type": "document"}
    )

@pytest.fixture
def sample_query():
    return QueryInput(query="teste", top_k=3)

class TestRAGService:
    def test_health_check(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_ingest_document(self, sample_document):
        response = client.post(
            "/ingest",
            json=sample_document.dict()
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "chunks_created" in data
    
    def test_query_documents(self, sample_query):
        response = client.post(
            "/query",
            json=sample_query.dict()
        )
        assert response.status_code == 200
        data = response.json()
        assert "answer" in data
        assert "sources" in data
        assert "confidence" in data
    
    def test_invalid_query(self):
        response = client.post(
            "/query",
            json={"query": "", "top_k": 0}  # Dados inválidos
        )
        assert response.status_code == 422  # Validation error

# Teste de integração
class TestIntegration:
    def test_full_workflow(self, sample_document, sample_query):
        # 1. Ingest document
        ingest_response = client.post(
            "/ingest",
            json=sample_document.dict()
        )
        assert ingest_response.status_code == 200
        
        # 2. Query document
        query_response = client.post(
            "/query",
            json=sample_query.dict()
        )
        assert query_response.status_code == 200
        
        # 3. Verificar resposta tem contexto do documento
        data = query_response.json()
        assert len(data["sources"]) > 0
```

## 🔍 CASOS DE USO REAIS

### 1. Sistema de Atendimento ao Cliente
- **Problema**: Atendentes precisam acessar milhares de documentos
- **Solução**: RAG com ChromaDB + FastAPI
- **ROI**: 70% redução no tempo de resposta

### 2. Análise de Contratos Jurídicos  
- **Problema**: Revisão manual de centenas de contratos
- **Solução**: Unstructured + LangChain + GPT-4
- **ROI**: 90% redução no tempo de análise

### 3. Dashboard Executivo
- **Problema**: Relatórios manuais demorados
- **Solução**: Pandas + Streamlit + Plotly
- **ROI**: Relatórios em tempo real

### 4. Automação de Processos
- **Problema**: Workflows manuais complexos
- **Solução**: LangGraph + FastAPI + Redis
- **ROI**: 80% redução de trabalho manual

## 🎯 MÉTRICAS DE SUCESSO
- ⚡ **Performance**: < 2s tempo de resposta
- 🎯 **Precisão**: > 90% respostas corretas
- 🛡️ **Disponibilidade**: > 99.9% uptime
- 💰 **ROI**: > 300% retorno em 6 meses