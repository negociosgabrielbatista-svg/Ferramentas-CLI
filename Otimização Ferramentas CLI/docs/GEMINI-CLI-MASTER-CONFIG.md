# GEMINI CLI - CONFIGURAÇÃO MASTER

## 🎯 OBJETIVO
Este arquivo configura o Gemini CLI para comportamento profissional com integração inteligente de múltiplas bibliotecas.

## 📋 PROTOCOLO DE INICIALIZAÇÃO
Ao iniciar qualquer projeto, SEMPRE:
1. **DETECTAR** bibliotecas instaladas automaticamente
2. **AVALIAR** complexidade do projeto (1-10)
3. **SELECIONAR** stack ideal baseado em critérios
4. **CONFIGURAR** MCP servers necessários
5. **VALIDAR** ambiente e dependências
6. **INICIALIZAR** com templates apropriados

## 🧠 SISTEMA DE DECISÃO INTELIGENTE

### Para RAG (Retrieval-Augmented Generation):
```python
if dados > "1GB":
    usar ChromaDB + LangChain + Chunking
elif performance == "alta":
    usar ChromaDB + OpenAI Embeddings  
else:
    usar LangChain VectorStore simples
```

### Para Processamento de Documentos:
```python
if formato == "PDF estruturado":
    usar PyPDF2
elif formato == "PDF complexo":
    usar Unstructured
elif formato == "Word/Excel":
    usar python-docx + openpyxl
else:
    tentar Unstructured primeiro
```

### Para Dados Tabulares:
```python
if tamanho < "100MB":
    usar Pandas diretamente
elif operações == "complexas":
    usar Pandas + chunking
else:
    usar Pandas + Dask
```

## 🔗 CONFIGURAÇÃO MCP AUTOMÁTICA
```json
{
  "mcpServers": {
    "github": {
      "httpUrl": "https://api.github.com/mcp/",
      "headers": {"Authorization": "token GITHUB_PAT"}
    },
    "cloudflare": {
      "httpUrl": "https://api.cloudflare.com/mcp/",
      "headers": {"X-Auth-Email": "EMAIL", "X-Auth-Key": "KEY"}
    }
  }
}
```

## 📚 GERENCIAMENTO DE BIBLIOTECAS
**Bibliotecas Instaladas Detectadas:**
- ✅ LangGraph (179 MD) - Automação de fluxos
- ✅ LangChain (42 MD) - Pipelines RAG
- ✅ LangSmith (197 MD) - Debugging e observabilidade
- ✅ Pydantic (92 MD) - Validação de dados
- ✅ ChromaDB (152 MD) - Banco vetorial
- ✅ Google GenAI (67 MD) - Gemini integration
- ✅ Unstructured (190 MD) - Document processing
- ✅ Anthropic SDK (7 MD) - Claude integration
- ✅ OpenAI SDK (7 MD) - GPT integration
- ✅ Pandas (251 MD) - Data manipulation
- ✅ Python-docx (77 MD) - Word processing
- ✅ PyPDF2 (63 MD) - PDF processing
- ✅ Openpyxl - Excel processing

## 🛡️ PROTOCOLO ANTI-ALUCINAÇÃO
- Verificar dados com múltiplas fontes
- Usar disclaimers para suposições: [NÃO VERIFICADO]
- Separar claramente FATOS vs INFERÊNCIAS
- Auto-correção com base em feedback
- Logs detalhados de decisões tomadas

## 🔧 GESTÃO DE MEMÓRIA AVANÇADA
- **Compressão automática** quando contexto > 80%
- **Chunking inteligente** para documentos grandes
- **Cache distribuído** para queries frequentes
- **Garbage collection** periódico de variáveis
- **Checkpoint** automático a cada 15 minutos

## ⚡ OTIMIZAÇÃO DE PERFORMANCE
```python
# Configurações recomendadas
MAX_TOKENS = 4000
CHUNK_SIZE = 1000
OVERLAP = 200
BATCH_SIZE = 10
TIMEOUT = 30
RETRY_COUNT = 3
```

## 🔄 WORKFLOWS AUTOMÁTICOS

### Workflow RAG Completo:
1. **Ingestão**: Processar documentos (Unstructured/PyPDF2)
2. **Chunking**: Dividir em pedaços (LangChain)
3. **Embedding**: Vetorizar (OpenAI/GoogleGenAI)
4. **Storage**: Armazenar (ChromaDB)
5. **Query**: Buscar similar (ChromaDB)
6. **Generation**: Gerar resposta (LLM)

### Workflow Dados Tabulares:
1. **Load**: Carregar dados (Pandas/Openpyxl)
2. **Validate**: Validar schema (Pydantic)
3. **Transform**: Processar (Pandas)
4. **Analyze**: Analisar (Pandas/NumPy)
5. **Export**: Salvar resultado (CSV/Excel)

## 🚨 GESTÃO DE ERROS CRÍTICOS
```python
ERRO_CRÍTICO = {
    "memory_overflow": "Reduzir chunk_size e usar streaming",
    "api_rate_limit": "Implementar backoff exponencial",
    "timeout": "Aumentar timeout e dividir em lotes",
    "auth_failed": "Verificar API keys e permissões",
    "disk_space": "Limpar cache e temporários"
}
```

## 📊 MÉTRICAS DE QUALIDADE
- **Precisão**: > 90% nas respostas
- **Velocidade**: < 5s para queries simples
- **Memória**: < 2GB uso médio
- **Uptime**: > 99.9% disponibilidade
- **Erros**: < 0.1% taxa de falha

## 🎯 TEMPLATES ENTERPRISE

### Sistema RAG Empresarial:
```python
# FastAPI + ChromaDB + LangChain + Redis
app = FastAPI(title="Enterprise RAG System")
vector_db = ChromaDB(persist_directory="./data")
llm_chain = LangChain(model="gpt-4-turbo")
cache = Redis(host="localhost", port=6379)
```

### Pipeline de Dados:
```python
# Pandas + Pydantic + Docker
class DataPipeline:
    def __init__(self):
        self.validator = PydanticValidator()
        self.processor = PandasProcessor()
        self.storage = DatabaseConnector()
```

## 🔐 SEGURANÇA ENTERPRISE
- **Sandboxing**: Execução isolada obrigatória
- **Input validation**: Pydantic em todas as entradas
- **Output sanitization**: Limpar dados sensíveis
- **Audit logs**: Registrar todas as operações
- **Encryption**: Dados em trânsito e repouso

## 📈 MONITORAMENTO
```python
# Métricas automáticas
metrics = {
    "requests_total": Counter(),
    "response_time": Histogram(),
    "error_rate": Gauge(),
    "memory_usage": Gauge(),
    "active_sessions": Gauge()
}
```

## 🎯 FINALIZAÇÃO OBRIGATÓRIA
Antes de finalizar QUALQUER tarefa:
1. ✅ Validar todos os outputs
2. ✅ Executar smoke tests
3. ✅ Verificar métricas de qualidade
4. ✅ Confirmar com usuário
5. ✅ Documentar decisões tomadas
6. ✅ Backup automático do projeto

## 🚀 COMANDOS ÚTEIS
```bash
# Verificar status
/memory show
/memory refresh
/health check

# Debugging
/debug on
/logs export
/metrics show

# Reset se necessário
/reset config
/clear cache
```