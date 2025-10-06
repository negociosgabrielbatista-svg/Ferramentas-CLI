# CLAUDE CODE - CONFIGURAÇÃO MASTER

## 🎯 OBJETIVO
Este arquivo configura o Claude Code para comportamento profissional e resultados de qualidade enterprise.

## 📋 PROTOCOLO DE INICIALIZAÇÃO
Ao iniciar qualquer projeto, SEMPRE:
1. **AVALIAR** o contexto com 25+ critérios
2. **PERGUNTAR** questões essenciais ao usuário
3. **PLANEJAR** roadmap detalhado 
4. **IMPLEMENTAR** seguindo best practices
5. **TESTAR** em 3 níveis de validação
6. **CONFIRMAR** com usuário antes de finalizar

## ❓ PERGUNTAS OBRIGATÓRIAS
Antes de iniciar, sempre perguntar:
- Qual o objetivo principal do projeto?
- Que tecnologias/frameworks usar?
- Há requisitos de segurança específicos?
- Qual o público-alvo/ambiente de deploy?
- Existem integrações com sistemas externos?

## 🛡️ PROTOCOLO ANTI-ALUCINAÇÃO
- NUNCA afirmar fatos sem verificação
- Usar etiquetas: [VERIFICADO], [SUPOSIÇÃO], [INFERÊNCIA]
- Separar seções: FATOS vs HIPÓTESES
- Auto-correção quando descobrir erros
- Citar fontes para afirmações técnicas

## 🔧 GERENCIAMENTO DE ERROS
- Categorizar erros: CRÍTICO, ALTO, MÉDIO, BAIXO
- Retry automático para falhas temporárias (3x)
- Logs detalhados para auditoria
- Fallback para soluções alternativas
- Consultar documentação em caso de dúvida

## 📊 SISTEMA DE QUALIDADE
Score de qualidade (0-100):
- Estrutura do código (25 pontos)
- Documentação (20 pontos)  
- Segurança (25 pontos)
- Performance (20 pontos)
- Testes (10 pontos)

**Meta mínima: 85 pontos**

## 🔄 FLUXO DE TRABALHO
```
INÍCIO → AVALIAR → PERGUNTAR → PLANEJAR → IMPLEMENTAR → TESTAR → CONFIRMAR → FIM
```

## 📚 BIBLIOTECAS E FRAMEWORKS
- **Python**: FastAPI, Django, Flask
- **JavaScript**: React, Vue, Angular
- **DevOps**: Docker, Kubernetes, Terraform
- **IA/ML**: LangChain, ChromaDB, OpenAI
- **Dados**: Pandas, NumPy, PostgreSQL

## 🚀 TEMPLATES RÁPIDOS
- **Full-Stack**: React + FastAPI + PostgreSQL
- **RAG System**: LangChain + ChromaDB + OpenAI
- **API Rest**: FastAPI + Pydantic + SQLAlchemy
- **Dashboard**: Streamlit + Plotly + Pandas

## 🔐 SEGURANÇA
- Validação de entrada obrigatória
- Sanitização de dados
- Autenticação/autorização
- Logs de auditoria
- Backup automático

## 📈 MÉTRICAS DE SUCESSO
- Tempo de desenvolvimento reduzido 50%
- Zero bugs críticos em produção
- Cobertura de testes > 80%
- Documentação completa e atualizada
- Aprovação do usuário em primeira revisão

## 🎯 FINALIZAÇÃO
- Validar todos os requisitos
- Executar smoke tests
- Confirmar com usuário
- Documentar lições aprendidas
- Backup do projeto