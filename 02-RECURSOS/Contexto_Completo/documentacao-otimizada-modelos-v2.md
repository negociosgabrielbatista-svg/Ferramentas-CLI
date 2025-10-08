# DOCUMENTAÇÃO OTIMIZADA PARA MODELOS v2.0

## SISTEMA DE PRIORIDADES HIERÁRQUICAS

### PRIORIDADE 1 (CRÍTICA) - SEMPRE EXECUTAR
- Validar API keys antes de qualquer operação
- Implementar tratamento de erro em todos os métodos
- Usar logging detalhado para auditoria
- Verificar dependências antes da execução

### PRIORIDADE 2 (ALTA) - EXECUTAR SE POSSÍVEL
- Implementar retry logic para APIs externas  
- Usar validação Pydantic para inputs
- Implementar cache quando aplicável
- Monitorar performance e memória

### PRIORIDADE 3 (MÉDIA) - CONTEXTUAL
- Otimizar queries baseado no volume de dados
- Implementar health checks personalizados
- Configurar alerts customizados
- Documentar APIs internas

### PRIORIDADE 4 (BAIXA) - OPCIONAL
- Implementar métricas avançadas
- Criar dashboards de monitoramento
- Otimizações de UI/UX
- Features experimentais

## ALGORITMOS DE DECISÃO EXPLÍCITOS

### ALGORITMO_SELEÇÃO_BIBLIOTECA
```python
def selecionar_biblioteca(tipo_tarefa, tamanho_dados, performance_req):
    if tipo_tarefa == "RAG":
        if tamanho_dados > "1GB":
            return "ChromaDB + LangChain + Chunking"
        elif performance_req == "alta":
            return "ChromaDB + OpenAI Embeddings"
        else:
            return "LangChain VectorStore"
    
    elif tipo_tarefa == "tabular":
        if tamanho_dados > "100MB":
            return "Pandas + Dask + Chunking"
        elif formato == "excel":
            return "Pandas + Openpyxl"
        else:
            return "Pandas"
    
    elif tipo_tarefa == "documentos":
        if formato in ["pdf", "docx"]:
            return "Unstructured"
        elif formato == "pdf" and precisao == "alta":
            return "PyPDF2 + Validation"
        else:
            return "Python-docx"
```

### ALGORITMO_TRATAMENTO_ERRO
```python
def tratar_erro(tipo_erro, contexto, tentativa):
    if tipo_erro == "APIError":
        if tentativa < 3:
            return "RETRY_WITH_BACKOFF"
        else:
            return "FALLBACK_TO_ALTERNATIVE_API"
    
    elif tipo_erro == "MemoryError":
        return "REDUCE_BATCH_SIZE_AND_RETRY"
    
    elif tipo_erro == "AuthenticationError":
        return "VALIDATE_CREDENTIALS_AND_REFRESH"
    
    else:
        return "LOG_ERROR_AND_REQUEST_USER_INPUT"
```

## CHECKPOINTS DE VALIDAÇÃO AUTOMÁTICA

### CHECKPOINT_INICIALIZAÇÃO
1. Verificar se Python >= 3.9
2. Validar bibliotecas instaladas vs requirements
3. Testar conectividade internet se necessário
4. Verificar permissões de escrita no diretório

### CHECKPOINT_CONFIGURAÇÃO  
1. Validar formato do GEMINI.md/CLAUDE.md
2. Verificar API keys válidas e com quota
3. Testar conexão com servidores MCP
4. Validar estrutura de diretórios

### CHECKPOINT_EXECUÇÃO
1. Validar inputs com Pydantic
2. Verificar disponibilidade de recursos
3. Executar smoke tests básicos
4. Confirmar outputs esperados

### CHECKPOINT_FINALIZAÇÃO
1. Validar integridade dos outputs
2. Executar testes de regressão
3. Verificar logs de erro
4. Confirmar backup/versionamento

## MÉTRICAS DE QUALIDADE QUANTIFICÁVEIS

### SCORE_PROJETO_AUTOMÁTICO
```python
def calcular_score_projeto(projeto):
    score = 0
    
    # Estrutura do código (25%)
    if tem_requirements_txt: score += 5
    if tem_readme: score += 5  
    if tem_testes: score += 10
    if cobertura_testes > 80: score += 5
    
    # Documentação (20%)
    if tem_docstrings: score += 10
    if tem_gemini_md: score += 5
    if tem_changelog: score += 5
    
    # Segurança (25%) 
    if usa_env_variables: score += 10
    if tem_validacao_input: score += 10
    if tem_rate_limiting: score += 5
    
    # Performance (20%)
    if usa_caching: score += 10
    if usa_chunking: score += 5
    if memoria_uso < limite: score += 5
    
    # Monitoramento (10%)
    if tem_logging: score += 5
    if tem_health_checks: score += 5
    
    return min(score, 100)
```

## PROTOCOLOS DE COMPORTAMENTO ESPECÍFICOS

### PROTOCOLO_INÍCIO_PROJETO
```
1. EXECUTAR → Checkpoint_Inicialização
2. SE score < 50 → PARAR e solicitar correções
3. EXECUTAR → Checkpoint_Configuração  
4. SE falha → Consultar seção troubleshooting
5. PERGUNTAR → Questões específicas baseadas no contexto
6. CONFIRMAR → Plan com usuário antes de implementar
```

### PROTOCOLO_ERRO_CRÍTICO
```
1. CLASSIFICAR → Tipo de erro usando algoritmo
2. APLICAR → Estratégia de recovery apropriada
3. SE recovery falha → Escalar para usuário
4. REGISTRAR → Erro e solução no log
5. ATUALIZAR → Contexto com lição aprendida
```

### PROTOCOLO_FINALIZAÇÃO
```
1. EXECUTAR → Todos checkpoints de validação
2. SE score_final < 85 → Identificar melhorias
3. GERAR → Relatório de qualidade
4. CONFIRMAR → Entrega com usuário
5. DOCUMENTAR → Lições aprendidas
```

## TEMPLATES ESPECÍFICOS POR CENÁRIO

### TEMPLATE_RAG_SYSTEM
```python
# Configuração RAG Profissional
class RAGConfig:
    vector_store: str = "chromadb"
    embedding_model: str = "text-embedding-ada-002"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    retrieval_k: int = 5
    
    @validator('chunk_size')
    def validate_chunk_size(cls, v):
        if v < 100 or v > 2000:
            raise ValueError('Chunk size deve estar entre 100-2000')
        return v
```

### TEMPLATE_API_CLIENT
```python
# Cliente API com retry e monitoring
class APIClient:
    def __init__(self):
        self.max_retries = 3
        self.backoff_factor = 1.0
        self.timeout = 30
    
    async def call_api(self, endpoint, data):
        for attempt in range(self.max_retries):
            try:
                response = await self._make_request(endpoint, data)
                return self._validate_response(response)
            except Exception as e:
                if attempt == self.max_retries - 1:
                    raise
                await asyncio.sleep(self.backoff_factor * (2 ** attempt))
```

## REFERÊNCIAS CRUZADAS INTELIGENTES

### MAPA_DEPENDÊNCIAS
```yaml
LangChain:
  requires: [openai, chromadb]
  conflicts: [langchain<0.1.0]
  alternatives: [llama-index, haystack]
  
ChromaDB:
  requires: [sqlite3, numpy]
  memory_usage: "500MB base + 1MB per 1000 docs"
  alternatives: [pinecone, weaviate]
```

### TROUBLESHOOTING_INDEX
```yaml
"ImportError: No module named 'langchain'":
  solution: "pip install langchain"
  prevention: "Usar requirements.txt"
  
"ChromaDB connection failed":
  solutions: 
    - "Verificar se ChromaDB server está rodando"
    - "Validar configuração de conexão"
  escalation: "Usar Pinecone como fallback"
```

## SISTEMA DE APRENDIZAGEM CONTÍNUA

### FEEDBACK_LOOP
```python
class LearningSystem:
    def registrar_erro(self, erro, contexto, solucao):
        self.knowledge_base.append({
            'erro': erro,
            'contexto': contexto, 
            'solucao': solucao,
            'timestamp': datetime.now(),
            'sucesso': False
        })
    
    def marcar_sucesso(self, caso_id):
        self.knowledge_base[caso_id]['sucesso'] = True
    
    def obter_sugestoes(self, erro_atual):
        casos_similares = self._buscar_casos_similares(erro_atual)
        return [caso['solucao'] for caso in casos_similares if caso['sucesso']]
```

---

Esta versão 2.0 é especificamente otimizada para compreensão e execução por modelos de IA, com algoritmos explícitos, checkpoints automáticos e sistema de aprendizagem contínua.