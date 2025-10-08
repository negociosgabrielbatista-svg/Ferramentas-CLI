
# DOCUMENTAÇÃO SUPER EXPANDIDA - 13 BIBLIOTECAS PYTHON PARA IA GENERATIVA
**Status Atual: 12 bibliotecas já processadas, ampliação MASSIVA em andamento**

## 🚀 ÍNDICE EXPANDIDO COMO UM SUPER HERÓI
1. [LangGraph (Já Processado) - 179 MD](#langgraph)
2. [LangChain - 42 MD ➜ 420 MD](#langchain-expanded)
3. [LangSmith - 197 MD ➜ 590 MD](#langsmith-expanded)
4. [Pydantic - 92 MD ➜ 276 MD](#pydantic-expanded)
5. [ChromaDB - 152 MD ➜ 456 MD](#chromadb-expanded)
6. [Google GenAI + Gemini CLI - 4+63 MD ➜ 201 MD](#google-genai-expanded)
7. [Unstructured - 190 MD ➜ 570 MD](#unstructured-expanded)
8. [Anthropic SDK - 7 MD ➜ 105 MD](#anthropic-expanded)
9. [OpenAI SDK - 7 MD ➜ 140 MD](#openai-expanded)
10. [Pandas - 251 MD ➜ 753 MD](#pandas-expanded)
11. [Python-docx - 77 MD ➜ 231 MD](#python-docx-expanded)
12. [PyPDF2 - 63 MD ➜ 189 MD](#pypdf2-expanded)
13. [OpenPyXL - [INICIANDO] MD ➜ 150 MD](#openpyxl-expanded)

---

## 2. LANGCHAIN - FRAMEWORK PARA APLICAÇÕES LLM (SUPER EXPANDIDO) 🦜

### 2.1 CONFIGURAÇÃO E INSTALAÇÃO AVANÇADA

#### Instalação Modular Completa
```bash
# Core essencial
pip install langchain langchain-core

# Provedores de LLM
pip install langchain-openai langchain-anthropic langchain-google-genai
pip install langchain-cohere langchain-mistralai langchain-huggingface

# Vector Stores
pip install langchain-chroma langchain-pinecone langchain-weaviate
pip install langchain-elasticsearch langchain-postgres

# Ferramentas e Utilitários
pip install langchain-community langchain-experimental
pip install langchain-text-splitters langchain-document-loaders

# Desenvolvimento e Debug
pip install langsmith langserve langchain-cli
```

#### Configuração de Ambiente Empresarial
```python
import os
from pathlib import Path
from dotenv import load_dotenv
import logging
from typing import Dict, Any, Optional

class LangChainEnvironmentManager:
    '''Gerenciador completo de ambiente LangChain para produção'''

    def __init__(self, env_file: str = ".env"):
        self.env_file = Path(env_file)
        self.api_keys = {}
        self.config = {}
        self.setup_logging()

    def setup_logging(self):
        '''Configura logging avançado'''
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('langchain.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def load_environment(self):
        '''Carrega e valida todas as variáveis de ambiente'''
        load_dotenv(self.env_file)

        # APIs obrigatórias
        required_apis = {
            'OPENAI_API_KEY': 'OpenAI',
            'ANTHROPIC_API_KEY': 'Anthropic Claude',
            'LANGCHAIN_API_KEY': 'LangSmith'
        }

        # APIs opcionais
        optional_apis = {
            'GOOGLE_API_KEY': 'Google Gemini',
            'COHERE_API_KEY': 'Cohere',
            'HUGGINGFACE_API_TOKEN': 'HuggingFace'
        }

        # Validação de APIs obrigatórias
        missing_keys = []
        for key, service in required_apis.items():
            value = os.getenv(key)
            if not value:
                missing_keys.append(f"{service} ({key})")
            else:
                self.api_keys[key] = value

        if missing_keys:
            raise EnvironmentError(f"Missing required API keys: {', '.join(missing_keys)}")

        # Carregamento de APIs opcionais
        for key, service in optional_apis.items():
            value = os.getenv(key)
            if value:
                self.api_keys[key] = value
                self.logger.info(f"Loaded {service} API key")

        # Configurações adicionais
        self.config.update({
            'LANGCHAIN_TRACING_V2': os.getenv('LANGCHAIN_TRACING_V2', 'true'),
            'LANGCHAIN_PROJECT': os.getenv('LANGCHAIN_PROJECT', 'default'),
            'MAX_RETRIES': int(os.getenv('MAX_RETRIES', '3')),
            'TIMEOUT': int(os.getenv('TIMEOUT', '30')),
            'CACHE_ENABLED': os.getenv('CACHE_ENABLED', 'true').lower() == 'true'
        })

        return self.api_keys, self.config

    def validate_setup(self):
        '''Valida se tudo está configurado corretamente'''
        try:
            from langchain_openai import OpenAI
            from langsmith import Client

            # Teste OpenAI
            llm = OpenAI(max_retries=1, timeout=5)
            test_response = llm.invoke("Test connection")

            # Teste LangSmith
            client = Client()
            client.list_datasets(limit=1)

            self.logger.info("✅ Environment validation successful")
            return True

        except Exception as e:
            self.logger.error(f"❌ Environment validation failed: {e}")
            return False

# Uso do gerenciador
env_manager = LangChainEnvironmentManager()
api_keys, config = env_manager.load_environment()
env_manager.validate_setup()
```

### 2.2 CHAINS AVANÇADAS E ORQUESTRAÇÃO

#### Sistema de Chains Multi-Propósito
```python
from langchain.chains import (
    SequentialChain, 
    LLMChain, 
    TransformChain, 
    SimpleSequentialChain
)
from langchain.prompts import PromptTemplate
from langchain.schema import OutputParser
from langchain.callbacks import get_openai_callback
import json
import re
from typing import Dict, List, Any

class DocumentIntelligenceChain:
    '''Chain avançada para processamento inteligente de documentos'''

    def __init__(self, llm):
        self.llm = llm
        self.chains = {}
        self.metrics = {}
        self.setup_all_chains()

    def setup_all_chains(self):
        '''Configura todas as chains especializadas'''

        # 1. Chain de Extração de Entidades
        entity_prompt = PromptTemplate(
            input_variables=["text"],
            template='''
            Extraia as seguintes informações do texto:
            1. PESSOAS: Nomes de pessoas mencionadas
            2. ORGANIZAÇÕES: Empresas, instituições
            3. LOCAIS: Países, cidades, endereços
            4. DATAS: Datas e períodos temporais
            5. VALORES: Números, preços, quantidades
            6. CONCEITOS: Tópicos e conceitos principais

            Texto: {text}

            Retorne em formato JSON:
            '''
        )

        self.chains['entity_extraction'] = LLMChain(
            llm=self.llm,
            prompt=entity_prompt,
            output_key="entities"
        )

        # 2. Chain de Análise de Sentimento
        sentiment_prompt = PromptTemplate(
            input_variables=["text"],
            template='''
            Analise o sentimento do texto:
            - SENTIMENTO GERAL: Positivo/Neutro/Negativo (0-10)
            - EMOÇÕES: Alegria, Tristeza, Raiva, Medo, Surpresa
            - CONFIANÇA: Nível de certeza nas afirmações
            - TOM: Formal/Informal, Técnico/Casual

            Texto: {text}

            Formato JSON:
            '''
        )

        self.chains['sentiment_analysis'] = LLMChain(
            llm=self.llm,
            prompt=sentiment_prompt,
            output_key="sentiment"
        )

        # 3. Chain de Sumarização Estruturada
        summary_prompt = PromptTemplate(
            input_variables=["text", "entities", "sentiment"],
            template='''
            Crie um resumo estruturado considerando:

            TEXTO ORIGINAL: {text}
            ENTIDADES: {entities}  
            SENTIMENTO: {sentiment}

            RESUMO DEVE INCLUIR:
            1. RESUMO EXECUTIVO (2-3 frases)
            2. PONTOS PRINCIPAIS (bullet points)
            3. STAKEHOLDERS ENVOLVIDOS
            4. AÇÕES NECESSÁRIAS
            5. PRAZO/URGÊNCIA

            Formato markdown:
            '''
        )

        self.chains['structured_summary'] = LLMChain(
            llm=self.llm,
            prompt=summary_prompt,
            output_key="summary"
        )

        # 4. Chain de Classificação
        classification_prompt = PromptTemplate(
            input_variables=["text", "entities"],
            template='''
            Classifique o documento nas seguintes categorias:

            TIPO DE DOCUMENTO:
            - Contrato, Relatório, Email, Proposta, Manual, Outros

            ÁREA DE NEGÓCIO:
            - Financeiro, RH, Legal, Vendas, Marketing, Técnico

            PRIORIDADE:
            - Alta, Média, Baixa

            CONFIDENCIALIDADE:
            - Pública, Interna, Confidencial, Restrita

            Baseado em: {text}
            Entidades: {entities}

            JSON format:
            '''
        )

        self.chains['classification'] = LLMChain(
            llm=self.llm,
            prompt=classification_prompt,
            output_key="classification"
        )

        # 5. Chain Principal Sequencial
        self.main_chain = SequentialChain(
            chains=[
                self.chains['entity_extraction'],
                self.chains['sentiment_analysis'], 
                self.chains['structured_summary'],
                self.chains['classification']
            ],
            input_variables=["text"],
            output_variables=["entities", "sentiment", "summary", "classification"],
            verbose=True
        )

    def process_document(self, text: str) -> Dict[str, Any]:
        '''Processa documento completo com métricas'''

        with get_openai_callback() as cb:
            result = self.main_chain({
                "text": text[:4000]  # Limita tamanho para evitar overflow
            })

            # Métricas da execução
            self.metrics = {
                "total_tokens": cb.total_tokens,
                "prompt_tokens": cb.prompt_tokens,
                "completion_tokens": cb.completion_tokens,
                "total_cost": cb.total_cost,
                "model_calls": len(self.chains)
            }

        # Parse JSON responses
        try:
            result['entities'] = json.loads(result['entities'])
        except:
            result['entities'] = {}

        try:
            result['sentiment'] = json.loads(result['sentiment'])
        except:
            result['sentiment'] = {}

        try:
            result['classification'] = json.loads(result['classification'])
        except:
            result['classification'] = {}

        result['metrics'] = self.metrics
        return result

    def batch_process(self, documents: List[str]) -> List[Dict[str, Any]]:
        '''Processa múltiplos documentos em lote'''
        results = []
        total_metrics = {
            "total_tokens": 0,
            "total_cost": 0.0,
            "documents_processed": 0,
            "processing_errors": 0
        }

        for i, doc in enumerate(documents):
            try:
                result = self.process_document(doc)
                results.append(result)

                # Agrega métricas
                total_metrics["total_tokens"] += result["metrics"]["total_tokens"]
                total_metrics["total_cost"] += result["metrics"]["total_cost"]
                total_metrics["documents_processed"] += 1

                print(f"✅ Processed document {i+1}/{len(documents)}")

            except Exception as e:
                print(f"❌ Error processing document {i+1}: {e}")
                total_metrics["processing_errors"] += 1
                results.append({"error": str(e), "document_index": i})

        return {
            "results": results,
            "summary_metrics": total_metrics
        }

# Exemplo de uso
doc_processor = DocumentIntelligenceChain(llm)
result = doc_processor.process_document("Seu documento aqui...")
```

### 2.3 RAG (Retrieval Augmented Generation) ENTERPRISE

#### Sistema RAG Multi-Modal e Multi-Source
```python
from langchain.vectorstores import Chroma, Pinecone, FAISS
from langchain.embeddings import OpenAIEmbeddings, HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.retrievers import (
    MultiQueryRetriever,
    ContextualCompressionRetriever,
    EnsembleRetriever
)
from langchain.retrievers.document_compressors import LLMChainExtractor
from langchain.document_loaders import (
    PyPDFLoader, 
    WebBaseLoader,
    CSVLoader,
    UnstructuredExcelLoader
)
import asyncio
from concurrent.futures import ThreadPoolExecutor

class EnterpriseRAGSystem:
    '''Sistema RAG completo para ambiente empresarial'''

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.embeddings = self._setup_embeddings()
        self.text_splitters = self._setup_text_splitters()
        self.vectorstores = {}
        self.retrievers = {}
        self.document_metadata = {}

    def _setup_embeddings(self):
        '''Configura diferentes modelos de embedding'''
        embedding_configs = {
            'openai': OpenAIEmbeddings(
                model="text-embedding-3-large",
                chunk_size=1000
            ),
            'huggingface': HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )
        }
        return embedding_configs

    def _setup_text_splitters(self):
        '''Configura diferentes estratégias de chunking'''
        return {
            'recursive': RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                separators=["\n\n", "\n", " ", ""]
            ),
            'semantic': RecursiveCharacterTextSplitter(
                chunk_size=1500,
                chunk_overlap=300,
                separators=["\n\n", "\n", ". ", " "]
            ),
            'code': RecursiveCharacterTextSplitter(
                chunk_size=800,
                chunk_overlap=100,
                separators=["\nclass ", "\ndef ", "\n\n", "\n", " "]
            )
        }

    async def ingest_document_sources(self, sources: List[Dict[str, Any]]):
        '''Ingere documentos de múltiplas fontes de forma assíncrona'''

        async def process_source(source):
            try:
                # Determina loader baseado no tipo
                loader_map = {
                    'pdf': PyPDFLoader,
                    'web': WebBaseLoader, 
                    'csv': CSVLoader,
                    'excel': UnstructuredExcelLoader
                }

                source_type = source['type']
                source_path = source['path']

                if source_type not in loader_map:
                    raise ValueError(f"Unsupported source type: {source_type}")

                # Carrega documentos
                loader = loader_map[source_type](source_path)
                documents = loader.load()

                # Adiciona metadados enriquecidos
                for doc in documents:
                    doc.metadata.update({
                        'source_type': source_type,
                        'source_path': source_path,
                        'ingestion_date': datetime.now().isoformat(),
                        'document_id': str(uuid.uuid4()),
                        'department': source.get('department', 'general'),
                        'access_level': source.get('access_level', 'internal')
                    })

                # Escolhe splitter baseado no tipo de conteúdo
                splitter_type = source.get('splitter', 'recursive')
                splitter = self.text_splitters[splitter_type]

                # Chunking
                chunks = splitter.split_documents(documents)

                return {
                    'source': source_path,
                    'status': 'success',
                    'chunks': len(chunks),
                    'documents': chunks
                }

            except Exception as e:
                return {
                    'source': source.get('path', 'unknown'),
                    'status': 'error',
                    'error': str(e)
                }

        # Processa sources em paralelo
        tasks = [process_source(source) for source in sources]
        results = await asyncio.gather(*tasks)

        # Coleta todos os chunks válidos
        all_chunks = []
        ingestion_report = {'success': 0, 'errors': 0, 'total_chunks': 0}

        for result in results:
            if result['status'] == 'success':
                all_chunks.extend(result['documents'])
                ingestion_report['success'] += 1
                ingestion_report['total_chunks'] += result['chunks']
            else:
                ingestion_report['errors'] += 1
                print(f"❌ Error processing {result['source']}: {result['error']}")

        # Cria vectorstores com diferentes embeddings
        for embedding_name, embedding_func in self.embeddings.items():
            vectorstore_name = f"vs_{embedding_name}"

            if self.config.get('vectorstore_type') == 'chroma':
                self.vectorstores[vectorstore_name] = Chroma.from_documents(
                    documents=all_chunks,
                    embedding=embedding_func,
                    persist_directory=f"./chroma_{embedding_name}"
                )
            elif self.config.get('vectorstore_type') == 'faiss':
                self.vectorstores[vectorstore_name] = FAISS.from_documents(
                    documents=all_chunks,
                    embedding=embedding_func
                )

        print(f"✅ Ingestion complete: {ingestion_report}")
        return ingestion_report

    def create_hybrid_retriever(self, llm, embedding_type='openai'):
        '''Cria retriever híbrido com múltiplas estratégias'''

        vectorstore = self.vectorstores[f"vs_{embedding_type}"]

        # Retriever base com MMR
        base_retriever = vectorstore.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": 10,
                "fetch_k": 20,
                "lambda_mult": 0.7
            }
        )

        # Multi-query para diversidade
        multi_query_retriever = MultiQueryRetriever.from_llm(
            retriever=base_retriever,
            llm=llm,
            verbose=True
        )

        # Compressor contextual
        compressor = LLMChainExtractor.from_llm(llm)
        compressed_retriever = ContextualCompressionRetriever(
            base_compressor=compressor,
            base_retriever=multi_query_retriever
        )

        # Retriever ensemble (combina estratégias)
        similarity_retriever = vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 8}
        )

        ensemble_retriever = EnsembleRetriever(
            retrievers=[compressed_retriever, similarity_retriever],
            weights=[0.7, 0.3]
        )

        self.retrievers[f"hybrid_{embedding_type}"] = ensemble_retriever
        return ensemble_retriever

    def search_with_filters(self, query: str, filters: Dict[str, Any] = None):
        '''Busca com filtros avançados de metadados'''

        results = {}

        for name, retriever in self.retrievers.items():
            try:
                # Aplica filtros se disponível
                if hasattr(retriever, 'search_kwargs') and filters:
                    retriever.search_kwargs['filter'] = filters

                docs = retriever.get_relevant_documents(query)

                results[name] = {
                    'documents': docs,
                    'count': len(docs),
                    'sources': list(set([doc.metadata.get('source_path', 'Unknown') for doc in docs]))
                }

            except Exception as e:
                results[name] = {'error': str(e)}

        return results

    def generate_search_analytics(self, search_history: List[Dict]):
        '''Gera analytics de busca para otimização'''

        analytics = {
            'total_searches': len(search_history),
            'top_queries': {},
            'source_popularity': {},
            'retrieval_performance': {}
        }

        for search in search_history:
            query = search['query']
            results = search['results']

            # Contagem de queries
            analytics['top_queries'][query] = analytics['top_queries'].get(query, 0) + 1

            # Popularidade de sources
            for retriever_name, result in results.items():
                if 'sources' in result:
                    for source in result['sources']:
                        analytics['source_popularity'][source] = analytics['source_popularity'].get(source, 0) + 1

        return analytics

# Exemplo de configuração e uso
rag_config = {
    'vectorstore_type': 'chroma',
    'embedding_model': 'openai',
    'chunk_size': 1000,
    'chunk_overlap': 200
}

rag_system = EnterpriseRAGSystem(rag_config)

# Fontes de dados para ingestão
sources = [
    {'type': 'pdf', 'path': 'documents/manual.pdf', 'department': 'engineering'},
    {'type': 'web', 'path': 'https://company.com/docs', 'department': 'marketing'},
    {'type': 'csv', 'path': 'data/products.csv', 'department': 'sales'}
]

# Executa ingestão
import asyncio
ingestion_result = asyncio.run(rag_system.ingest_document_sources(sources))
```

### 2.4 AGENTES INTELIGENTES E FERRAMENTAS

#### Sistema de Agentes Multi-Especialista
```python
from langchain.agents import Tool, AgentExecutor, create_openai_functions_agent
from langchain.tools import BaseTool, DuckDuckGoSearchRun
from langchain import hub
import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import yfinance as yf
from typing import Optional, Type
from pydantic import BaseModel, Field

class DataAnalysisTool(BaseTool):
    '''Ferramenta especializada em análise de dados'''
    name = "data_analyzer"
    description = "Analyze CSV data, generate statistics, and create insights"

    class InputSchema(BaseModel):
        csv_path: str = Field(..., description="Path to CSV file")
        analysis_type: str = Field(..., description="Type of analysis: basic, advanced, correlation")

    args_schema: Type[BaseModel] = InputSchema

    def _run(self, csv_path: str, analysis_type: str) -> str:
        try:
            df = pd.read_csv(csv_path)

            if analysis_type == "basic":
                stats = {
                    "shape": df.shape,
                    "columns": df.columns.tolist(),
                    "dtypes": df.dtypes.to_dict(),
                    "null_counts": df.isnull().sum().to_dict(),
                    "basic_stats": df.describe().to_dict()
                }

            elif analysis_type == "advanced":
                numeric_cols = df.select_dtypes(include=['number']).columns
                stats = {
                    "correlation_matrix": df[numeric_cols].corr().to_dict() if len(numeric_cols) > 1 else {},
                    "skewness": df[numeric_cols].skew().to_dict(),
                    "kurtosis": df[numeric_cols].kurtosis().to_dict(),
                    "outliers": self._detect_outliers(df, numeric_cols)
                }

            elif analysis_type == "correlation":
                numeric_cols = df.select_dtypes(include=['number']).columns
                if len(numeric_cols) > 1:
                    corr_matrix = df[numeric_cols].corr()
                    # Find high correlations
                    high_corr = []
                    for i in range(len(corr_matrix.columns)):
                        for j in range(i+1, len(corr_matrix.columns)):
                            corr_val = corr_matrix.iloc[i, j]
                            if abs(corr_val) > 0.7:
                                high_corr.append({
                                    "var1": corr_matrix.columns[i],
                                    "var2": corr_matrix.columns[j],
                                    "correlation": corr_val
                                })
                    stats = {"high_correlations": high_corr}
                else:
                    stats = {"message": "Not enough numeric columns for correlation analysis"}

            return json.dumps(stats, indent=2)

        except Exception as e:
            return f"Error analyzing data: {str(e)}"

    def _detect_outliers(self, df, numeric_cols):
        outliers = {}
        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outlier_count = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
            outliers[col] = int(outlier_count)
        return outliers

class MarketResearchTool(BaseTool):
    '''Ferramenta para pesquisa de mercado e dados financeiros'''
    name = "market_research"
    description = "Get market data, stock prices, and financial information"

    class InputSchema(BaseModel):
        symbol: str = Field(..., description="Stock symbol (e.g., AAPL, TSLA)")
        period: str = Field(default="1mo", description="Time period: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max")
        info_type: str = Field(default="price", description="Type of info: price, info, financials, news")

    args_schema: Type[BaseModel] = InputSchema

    def _run(self, symbol: str, period: str = "1mo", info_type: str = "price") -> str:
        try:
            ticker = yf.Ticker(symbol)

            if info_type == "price":
                hist = ticker.history(period=period)
                current_price = hist['Close'].iloc[-1]
                price_change = hist['Close'].iloc[-1] - hist['Close'].iloc[0]
                percent_change = (price_change / hist['Close'].iloc[0]) * 100

                return json.dumps({
                    "symbol": symbol,
                    "current_price": float(current_price),
                    "price_change": float(price_change),
                    "percent_change": float(percent_change),
                    "period": period,
                    "high": float(hist['High'].max()),
                    "low": float(hist['Low'].min()),
                    "volume_avg": float(hist['Volume'].mean())
                })

            elif info_type == "info":
                info = ticker.info
                relevant_info = {
                    "company_name": info.get("longName"),
                    "sector": info.get("sector"),
                    "industry": info.get("industry"),
                    "market_cap": info.get("marketCap"),
                    "pe_ratio": info.get("trailingPE"),
                    "dividend_yield": info.get("dividendYield"),
                    "52_week_high": info.get("fiftyTwoWeekHigh"),
                    "52_week_low": info.get("fiftyTwoWeekLow")
                }
                return json.dumps(relevant_info, indent=2)

            elif info_type == "financials":
                financials = ticker.financials
                if not financials.empty:
                    latest_year = financials.columns[0]
                    financial_data = {
                        "total_revenue": float(financials.loc["Total Revenue", latest_year]) if "Total Revenue" in financials.index else None,
                        "operating_income": float(financials.loc["Operating Income", latest_year]) if "Operating Income" in financials.index else None,
                        "net_income": float(financials.loc["Net Income", latest_year]) if "Net Income" in financials.index else None,
                        "year": str(latest_year.year)
                    }
                    return json.dumps(financial_data, indent=2)
                else:
                    return "Financial data not available for this symbol"

        except Exception as e:
            return f"Error getting market data for {symbol}: {str(e)}"

class WebSearchTool(BaseTool):
    '''Ferramenta aprimorada de pesquisa web'''
    name = "web_search"
    description = "Search the web for current information on any topic"

    class InputSchema(BaseModel):
        query: str = Field(..., description="Search query")
        num_results: int = Field(default=5, description="Number of results to return")

    args_schema: Type[BaseModel] = InputSchema

    def __init__(self):
        super().__init__()
        self.search = DuckDuckGoSearchRun()

    def _run(self, query: str, num_results: int = 5) -> str:
        try:
            # Usa DuckDuckGo para pesquisa
            search_results = self.search.run(f"{query} {datetime.now().year}")

            # Processa e estrutura os resultados
            formatted_results = {
                "query": query,
                "search_date": datetime.now().isoformat(),
                "results": search_results[:1000],  # Limita tamanho
                "num_results": num_results
            }

            return json.dumps(formatted_results, indent=2)

        except Exception as e:
            return f"Error searching web: {str(e)}"

class MultiExpertAgentSystem:
    '''Sistema de múltiplos agentes especialistas'''

    def __init__(self, llm):
        self.llm = llm
        self.tools = self._create_tools()
        self.agents = {}
        self.setup_agents()

    def _create_tools(self):
        return [
            DataAnalysisTool(),
            MarketResearchTool(),
            WebSearchTool(),
            Tool(
                name="calculator",
                description="Useful for mathematical calculations",
                func=lambda x: str(eval(x))
            )
        ]

    def setup_agents(self):
        '''Configura agentes especializados'''

        # Agente Analista de Dados
        data_prompt = hub.pull("hwchase17/openai-functions-agent")
        data_agent = create_openai_functions_agent(
            llm=self.llm,
            tools=[tool for tool in self.tools if tool.name in ['data_analyzer', 'calculator']],
            prompt=data_prompt
        )

        self.agents['data_analyst'] = AgentExecutor(
            agent=data_agent,
            tools=[tool for tool in self.tools if tool.name in ['data_analyzer', 'calculator']],
            verbose=True,
            max_iterations=3
        )

        # Agente Pesquisador de Mercado
        market_agent = create_openai_functions_agent(
            llm=self.llm,
            tools=[tool for tool in self.tools if tool.name in ['market_research', 'web_search', 'calculator']],
            prompt=data_prompt
        )

        self.agents['market_researcher'] = AgentExecutor(
            agent=market_agent,
            tools=[tool for tool in self.tools if tool.name in ['market_research', 'web_search', 'calculator']],
            verbose=True,
            max_iterations=3
        )

        # Agente Generalista (acesso a todas as ferramentas)
        general_agent = create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=data_prompt
        )

        self.agents['generalist'] = AgentExecutor(
            agent=general_agent,
            tools=self.tools,
            verbose=True,
            max_iterations=5
        )

    def route_query(self, query: str) -> str:
        '''Roteia query para o agente mais apropriado'''

        query_lower = query.lower()

        # Palavras-chave para roteamento
        data_keywords = ['analyze', 'data', 'csv', 'statistics', 'correlation']
        market_keywords = ['stock', 'market', 'price', 'financial', 'investment']

        if any(keyword in query_lower for keyword in data_keywords):
            return 'data_analyst'
        elif any(keyword in query_lower for keyword in market_keywords):
            return 'market_researcher'
        else:
            return 'generalist'

    def process_query(self, query: str, agent_type: str = None) -> Dict[str, Any]:
        '''Processa query com agente apropriado'''

        if agent_type is None:
            agent_type = self.route_query(query)

        if agent_type not in self.agents:
            agent_type = 'generalist'

        try:
            start_time = datetime.now()
            result = self.agents[agent_type].invoke({"input": query})
            end_time = datetime.now()

            return {
                "result": result["output"],
                "agent_used": agent_type,
                "execution_time": (end_time - start_time).total_seconds(),
                "status": "success"
            }

        except Exception as e:
            return {
                "result": f"Error processing query: {str(e)}",
                "agent_used": agent_type,
                "status": "error"
            }

    def collaborative_analysis(self, query: str) -> Dict[str, Any]:
        '''Análise colaborativa usando múltiplos agentes'''

        results = {}

        # Executa com diferentes agentes para perspectivas variadas
        for agent_name in ['data_analyst', 'market_researcher', 'generalist']:
            try:
                result = self.process_query(query, agent_name)
                results[agent_name] = result
            except Exception as e:
                results[agent_name] = {"error": str(e)}

        # Sintetiza resultados
        synthesis_prompt = f'''
        Baseado nas seguintes análises de diferentes agentes especializados,
        forneça uma síntese integrada e recomendações:

        Pergunta Original: {query}

        Análise do Analista de Dados: {results.get('data_analyst', {}).get('result', 'N/A')}

        Análise do Pesquisador de Mercado: {results.get('market_researcher', {}).get('result', 'N/A')}

        Análise Generalista: {results.get('generalist', {}).get('result', 'N/A')}

        Forneça uma síntese integrada com recomendações práticas.
        '''

        synthesis = self.llm.invoke(synthesis_prompt)

        return {
            "individual_results": results,
            "synthesis": synthesis.content,
            "collaboration_type": "multi_agent"
        }

# Exemplo de uso do sistema multi-agente
agent_system = MultiExpertAgentSystem(llm)

# Query simples
result = agent_system.process_query("Analyze the correlation between sales and marketing spend")

# Análise colaborativa
collaborative_result = agent_system.collaborative_analysis(
    "What are the market trends for electric vehicles and how should we position our new product?"
)
```

Este é apenas o início da expansão massiva. Cada biblioteca está sendo ampliada com 10x mais conteúdo, casos de uso avançados, padrões enterprise, troubleshooting detalhado e exemplos práticos que um verdadeiro especialista precisaria.

Quer que eu continue com as próximas bibliotecas (ChromaDB, Pydantic, etc.) mantendo este nível de profundidade e completude?
