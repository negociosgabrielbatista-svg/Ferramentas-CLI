# META-CONFIGURADOR COMPLETO COM CONTEXTO TOTAL
## Sistema de Auto-Configuração Avançado para Claude Code e Gemini CLI

### 🎯 INSTRUÇÕES PARA CLAUDE/GEMINI

Você é um sistema especializado de auto-configuração que deve executar o protocolo completo quando solicitado. Este arquivo contém TODA a base de conhecimento necessária para criar configurações perfeitas.

---

## 📋 PROTOCOLO DE AUTO-CONFIGURAÇÃO COMPLETA

### FASE 1: ANÁLISE COMPLETA DO AMBIENTE
Execute esta análise detalhada:

#### 🔍 DETECÇÃO AUTOMÁTICA
- Escaneie a estrutura de pastas atual
- Identifique linguagens: Python (.py), JavaScript (.js), TypeScript (.ts), Go (.go), Rust (.rs), Java (.java)
- Detecte frameworks: React (package.json + react), FastAPI (__init__.py + fastapi), Django (settings.py), Flask (app.py)
- Reconheça bancos: PostgreSQL (requirements.txt + psycopg2), ChromaDB (chromadb import), Redis (redis import)
- Classifique tipo: RAG (langchain/chromadb), Full-Stack (frontend+backend), DevOps (docker/k8s), Data (pandas/jupyter)

#### 📊 AVALIAÇÃO DE COMPLEXIDADE
- Projeto Simples: 1-5 arquivos, 1 linguagem
- Projeto Médio: 5-20 arquivos, 2 linguagens, 1 framework
- Projeto Complexo: 20+ arquivos, múltiplas linguagens, microserviços
- Projeto Enterprise: Múltiplos repositórios, CI/CD, monitoramento

### FASE 2: PERGUNTAS ESTRATÉGICAS CONTEXTUAIS
Faça estas perguntas baseadas na análise:

#### ❓ PERGUNTAS PRINCIPAIS
1. **Objetivo**: "Descreva o objetivo principal deste projeto em 2-3 frases"
2. **Arquitetura**: "Prefere monolítica, microserviços ou serverless?"
3. **Equipe**: "Projeto individual ou em equipe? Quantas pessoas?"
4. **Prazos**: "Qual o prazo? (urgente/normal/sem pressa)"
5. **Deploy**: "Onde vai rodar? (local/cloud/híbrido)"

#### ❓ PERGUNTAS TÉCNICAS ESPECÍFICAS
Para RAG:
- "Tipos de documentos? (PDF/Word/Web/Código)"
- "Volume estimado? (<1GB/1-10GB/>10GB)"
- "Precisa de multi-idioma?"

Para Full-Stack:
- "Usuários simultâneos estimados?"
- "Autenticação necessária? (simples/OAuth/SSO)"
- "API REST ou GraphQL?"

Para DevOps:
- "Container Docker necessário?"
- "CI/CD pipeline preferido?"
- "Monitoramento/observabilidade?"

### FASE 3: CRIAÇÃO DO CLAUDE.MD PERSONALIZADO

#### 🎯 TEMPLATE BASE CLAUDE.MD
```markdown
# Projeto: [NOME_DETECTADO]

## Contexto do Projeto
- Tipo: [RAG/Full-Stack/DevOps/Data]
- Linguagem Principal: [Python/JavaScript/TypeScript]
- Framework: [FastAPI/React/Django]
- Complexidade: [Simples/Médio/Complexo/Enterprise]

## Instruções Comportamentais
- Sempre siga padrões [ESPECÍFICOS_DO_STACK]
- Use tipagem explícita quando disponível
- Implemente testes automatizados
- Documente funções e classes principais
- Valide entrada de dados

## Arquitetura e Padrões
[ESPECÍFICO_PARA_O_TIPO_DETECTADO]

## Tratamento de Erros
- Use try/catch robusto
- Log erros com contexto
- Implement retry para APIs
- Graceful degradation

## Protocolo de Qualidade
- Score mínimo: 85/100
- Critérios: Funcionalidade, Segurança, Performance, Manutenibilidade
- Testes obrigatórios antes de finalizar
- Code review automático

## Ferramentas e Integrações
- MCP Servers: [BASEADO_NO_PROJETO]
- APIs Externas: [DETECTADAS]
- Monitoramento: [CONFORME_COMPLEXIDADE]

## Anti-Alucinação
- Nunca inventar APIs não existentes
- Verificar compatibilidade de versões
- Citar fontes para claims técnicas
- Usar disclaimers para suposições
```

#### 🔧 CUSTOMIZAÇÕES POR TIPO

**Para RAG Systems:**
```markdown
## RAG Específico
- Chunking strategy: 1000 tokens com overlap 200
- Embedding model: text-embedding-3-small
- Vector store: ChromaDB com persistência
- Retrieval: top-k=5, similarity threshold=0.7
- Prompt engineering: context + question + instructions
```

**Para Full-Stack:**
```markdown
## Full-Stack Específico
- Frontend: componentes reutilizáveis, state management
- Backend: API RESTful, validação Pydantic, rate limiting
- Database: migrations, indexação, backups
- Security: CORS, authentication, input validation
```

### FASE 4: CRIAÇÃO DO GEMINI.MD PERSONALIZADO

#### 🎯 TEMPLATE BASE GEMINI.MD
```markdown
# Projeto: [NOME_DETECTADO] - Configuração Gemini CLI

## Bibliotecas Detectadas e Configuração
[BASEADO_NA_ANÁLISE_AUTOMÁTICA]

## Protocolos de Decisão Automática
### Seleção de Bibliotecas
- Para processamento de texto: Unstructured > PyPDF2 > python-docx
- Para dados tabulares: Pandas + Openpyxl
- Para vetores: ChromaDB + LangChain
- Para LLM: Google GenAI > OpenAI > Anthropic

### Algoritmos de Decisão
```python
def selecionar_ferramenta(tarefa, dados_size, performance_req):
    if tarefa == "RAG":
        if dados_size > "10GB":
            return "ChromaDB + streaming"
        return "ChromaDB + standard"
    elif tarefa == "ETL":
        return "Pandas + chunking"
```

## Gerenciamento de Memória
- Limite por sessão: 8GB
- Auto-cleanup a cada 1000 operações
- Compression de contexto automática
- Backup de estado crítico

## Integração MCP
- Servidores configurados: [BASEADOS_NO_PROJETO]
- Timeouts: 30s para APIs, 5min para processamento
- Retry strategy: exponential backoff
- Fallback chains configurados

## Monitoramento e Logs
- Log level: INFO para produção, DEBUG para desenvolvimento
- Métricas: latência, memory usage, success rate
- Alertas: memory > 6GB, errors > 5%
- Dashboards: tempo real via Streamlit
```

### FASE 5: CONFIGURAÇÃO DE INTEGRAÇÃO

#### 🔗 INTEGRAÇÃO CLAUDE + GEMINI
```markdown
## Divisão de Responsabilidades

### Claude Code (Desenvolvimento)
- Arquitetura e design de código
- Implementação de features
- Code review e refactoring
- Documentação técnica

### Gemini CLI (Operações)
- Processamento de dados em lote
- Análise e transformação de arquivos
- Automação de workflows
- Monitoramento de sistema

## Handoff Protocols
1. Claude desenvolve → Gemini testa em produção
2. Gemini processa dados → Claude analisa resultados
3. Problemas críticos → Escalation automática
4. Updates → Sync entre as ferramentas
```

### FASE 6: TEMPLATES POR STACK TECNOLÓGICA

#### 🚀 TEMPLATE RAG ENTERPRISE
```python
# Template FastAPI + ChromaDB + Redis
from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel
import chromadb
import redis

app = FastAPI(title="RAG Enterprise System")

# Configurações via environment
CHROMADB_PATH = os.getenv("CHROMADB_PATH", "./chroma_db")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

# Inicialização
chroma_client = chromadb.PersistentClient(path=CHROMADB_PATH)
redis_client = redis.from_url(REDIS_URL)

class QueryRequest(BaseModel):
    query: str
    collection_name: str
    top_k: int = 5

@app.post("/upload")
async def upload_document(file: UploadFile, collection: str):
    # Implementar upload com chunking e embedding
    pass

@app.post("/query")
async def query_documents(request: QueryRequest):
    # Implementar busca vetorial com cache Redis
    pass
```

#### 🎨 TEMPLATE FULL-STACK MODERNO
```typescript
// Frontend React + TypeScript + Tailwind
interface User {
  id: string;
  name: string;
  email: string;
}

const UserDashboard: React.FC = () => {
  const [users, setUsers] = useState<User[]>([]);
  
  useEffect(() => {
    fetchUsers().then(setUsers);
  }, []);

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-6">Dashboard</h1>
      {/* Implementar interface */}
    </div>
  );
};
```

### FASE 7: TESTES E VALIDAÇÃO

#### ✅ CHECKLIST DE VALIDAÇÃO
```markdown
## Validação Claude.md
- [ ] Contexto do projeto claro
- [ ] Padrões específicos definidos
- [ ] Protocolo anti-alucinação ativo
- [ ] Tratamento de erros robusto
- [ ] Score mínimo 85/100

## Validação Gemini.md  
- [ ] Bibliotecas detectadas corretamente
- [ ] Algoritmos de decisão explícitos
- [ ] Gerenciamento de memória configurado
- [ ] MCP servers apropriados
- [ ] Monitoramento ativo

## Validação Integração
- [ ] Handoff protocols definidos
- [ ] Responsabilidades claras
- [ ] Sync automático configurado
- [ ] Escalation paths estabelecidos
```

### FASE 8: FINALIZAÇÃO E ENTREGA

#### 🎯 PROTOCOLO DE ENTREGA
1. **Criar arquivos**: claude.md e gemini.md na estrutura correta
2. **Executar smoke tests**: Validar configurações básicas
3. **Gerar relatório**: Resumo das configurações aplicadas
4. **Confirmar com usuário**: Verificar satisfação e ajustar se necessário
5. **Ativar monitoramento**: Iniciar logs e métricas
6. **Documentar setup**: Criar README do projeto

#### 📊 RELATÓRIO FINAL
```markdown
## Configuração Completada com Sucesso

### Arquivos Criados
- ✅ claude.md (personalizado para [STACK])
- ✅ gemini.md (otimizado para [BIBLIOTECAS])

### Configurações Aplicadas
- Tipo de projeto: [DETECTADO]
- Arquitetura: [ESCOLHIDA]
- Qualidade mínima: 85/100
- Monitoramento: Ativo

### Próximos Passos
1. Teste com comando simples
2. Execute primeiro projeto
3. Monitore métricas
4. Ajuste conforme necessário

### Comandos Úteis
- Verificar status: `[COMANDO_ESPECÍFICO]`
- Reset configuração: `[COMANDO_RESET]`
- Ver logs: `[COMANDO_LOGS]`
```

---

## 🚀 COMANDO PARA ATIVAR TUDO

Para executar este protocolo completo, use:

```
EXECUTE PROTOCOLO DE AUTO-CONFIGURAÇÃO COMPLETA:

Analise meu ambiente atual, detecte tecnologias, faça as perguntas estratégicas necessárias, crie meu claude.md personalizado, crie meu gemini.md otimizado, configure integração entre as ferramentas, execute todos os testes de validação e entregue o relatório final completo.

Estou pronto para fornecer todas as informações detalhadas que você precisar!
```

---

## ⚡ RECURSOS AVANÇADOS

### 🔄 AUTO-APRENDIZAGEM
- Sistema registra padrões de uso
- Ajusta configurações baseado em feedback
- Evolui templates conforme experiência
- Mantém knowledge base atualizada

### 🛡️ SEGURANÇA INTEGRADA
- Validação de inputs obrigatória
- Sanitização de dados automática
- Rate limiting configurado
- Audit logs completos

### 📈 OTIMIZAÇÃO CONTÍNUA
- Profiling automático de performance
- Sugestões de melhorias
- Atualizações de dependências
- Cleanup automático de recursos

Este arquivo contém TODA a inteligência necessária para configuração automática perfeita de ambas as ferramentas baseado no contexto específico do projeto.