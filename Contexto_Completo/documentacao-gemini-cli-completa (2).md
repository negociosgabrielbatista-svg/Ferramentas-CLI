# Documentação Completa: Configuração Avançada do GEMINI.md no Gemini CLI

## Introdução ao Gemini CLI e GEMINI.md

O Gemini CLI é uma ferramenta de linha de comando que permite interação direta com modelos de IA da Google, facilitando automação, programação assistida e operações avançadas. O arquivo GEMINI.md funciona como um sistema de contexto hierárquico que define instruções, regras de comportamento e configurações específicas para projetos.

### Principais Características

- **Contexto Hierárquico**: Suporte a configurações globais, por projeto e por subdiretório
- **Memória Persistente**: Instruções que permanecem ativas entre sessões
- **Integração MCP**: Extensão de capacidades através de Model Context Protocol
- **Comandos Dinâmicos**: Modificação de contexto durante execução

## Estrutura e Hierarquia do GEMINI.md

### Ordem de Carregamento

1. **Global**: `~/.gemini/GEMINI.md` - Instruções universais para todos os projetos
2. **Projeto**: `./GEMINI.md` - Regras específicas do projeto atual
3. **Subdiretório**: `./pasta/GEMINI.md` - Instruções para componentes específicos

### Comandos de Gerenciamento

```bash
# Visualizar contexto atual
/memory show

# Adicionar regra dinamicamente
/memory add "Sempre use TypeScript para novos arquivos"

# Refrescar contexto em sessões longas
/memory refresh

# Verificar configuração MCP
/mcp list
```

## Problemas Comuns e Soluções

### 1. Vazamentos de Memória

**Problema**: Crescimento exponencial de RAM durante sessões prolongadas
- Baseline: 200MB
- Após 2h: 800MB+ 
- Após 3h: 2.1GB+

**Soluções no GEMINI.md**:
```markdown
## Gerenciamento de Memória
- Use `/memory refresh` a cada 50 comandos
- Limite sessões a 2 horas máximo
- Implemente checkpoints automáticos
- Monitor uso RAM com alertas
```

### 2. Corrupção de Contexto

**Problema**: Perda de código durante operações `read_file` e `read_many_files`

**Soluções**:
```markdown
## Proteção de Contexto
- Sempre fazer backup antes de read_many_files
- Validar integridade dos arquivos lidos
- Usar checksums para verificação
- Implementar recovery automático
```

### 3. Alucinações (Taxa de 3-27%)

**Protocolo Anti-Alucinação**:
```markdown
## Protocolo Anti-Alucinação Obrigatório

### Regras de Verificação
- Nunca afirme fatos sem fonte clara
- Use etiquetas: [FATO], [ESPECULAÇÃO], [INFERÊNCIA], [NÃO VERIFICADO]
- Sempre corrija erros explicitamente em respostas subsequentes

### Estrutura de Resposta
1. **Fatos Verificados**: Informações com fonte
2. **Análises**: Interpretações baseadas em dados
3. **Especulações**: Hipóteses claramente marcadas
4. **Disclaimers**: Limitações e incertezas

### Frases Proibidas
- "Com certeza..."
- "Sempre funciona..."
- "Nunca falha..."
- "Todos os especialistas..."

### Substituições Obrigatórias
- "Baseado na documentação X..."
- "Segundo a fonte Y..."
- "Em minha análise limitada..."
- "Considerando as informações disponíveis..."
```

### 4. Falhas de Segurança

**Vulnerabilidade Crítica** (corrigida na v0.1.14):
- Injeção de comandos via arquivos GEMINI.md maliciosos
- Execução não autorizada de código

**Práticas de Segurança**:
```markdown
## Configuração de Segurança

### Ambiente
- Sempre use versão >= 0.1.14
- Execute em containers/sandbox quando possível
- Nunca execute com privilégios root
- Mantenha logs de auditoria

### Validação de Arquivos
- Verificar integridade de GEMINI.md
- Sanitizar entrada de usuário
- Validar comandos antes execução
- Backup automático antes modificações

### Monitoramento
- Alertas para comportamento anômalo
- Logs detalhados de operações críticas
- Revisão periódica de permissões
```

## Integração com Servidores MCP

### Configuração Básica

Arquivo `~/.gemini/settings.json`:
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_..."
      }
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed"],
      "env": {}
    },
    "postgres": {
      "command": "npx", 
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {
        "POSTGRES_CONNECTION_STRING": "postgresql://..."
      }
    }
  }
}
```

### MCP para GitHub

```markdown
## Configuração GitHub MCP

### Funcionalidades
- Criar/editar issues e PRs
- Buscar repositórios e código
- Gerenciar branches e commits
- Análise de código e reviews

### Exemplo GEMINI.md
```markdown
# Projeto com GitHub Integration

## GitHub Settings
- Repository: organization/project
- Default branch: main
- PR template: .github/pull_request_template.md
- Auto-assign reviewers: @senior-dev1, @senior-dev2

## Commit Guidelines
- Use conventional commits
- Maximum 50 chars no título
- Inclua issue number quando aplicável
- Sempre documente breaking changes
```
```

### MCP para ChromaDB

```markdown
## ChromaDB Configuration

### Collections Management
- Use naming convention: project_environment_version
- Implement automatic backup every 1000 insertions
- Set metadata standards for all documents

### Query Optimization  
- Index frequently searched fields
- Use batch operations for bulk inserts
- Implement connection pooling
- Cache frequent queries

### Example GEMINI.md
```markdown
# RAG System with ChromaDB

## Collection Settings
- Name: knowledge_base_prod_v1
- Distance metric: cosine
- Embedding model: text-embedding-ada-002
- Chunk size: 1000 chars with 200 overlap

## Data Pipeline
1. Document preprocessing with Unstructured
2. Text chunking with semantic boundaries  
3. Embedding generation with retry logic
4. Batch insertion with progress tracking
5. Index optimization post-insertion
```
```

## Templates Avançados por Cenário

### Template React TypeScript

```markdown
# Projeto: Dashboard React TypeScript

## Configuração do Ambiente
- Node.js: >= 18.0.0
- Package manager: pnpm (preferido) ou npm
- TypeScript: ~5.0.0
- React: ^18.2.0

## Estrutura de Arquivos
```
src/
├── components/        # Componentes reutilizáveis
├── pages/            # Páginas/rotas da aplicação
├── hooks/            # Custom hooks
├── services/         # Chamadas API e lógica de negócio
├── utils/            # Funções utilitárias
├── types/            # Definições TypeScript
└── styles/           # Arquivos CSS/SCSS
```

## Convenções de Código
- Componentes: PascalCase (ex: UserProfile)
- Arquivos: kebab-case (ex: user-profile.tsx)
- Hooks: camelCase com prefixo 'use' (ex: useUserData)
- Constantes: UPPER_SNAKE_CASE
- Interfaces: prefixo 'I' (ex: IUserProfile)

## Estado e Dados
- Use React Query para cache de dados server
- Zustand para estado global
- useState/useReducer para estado local
- Context API apenas para temas/configurações

## Tratamento de Erros
- Boundary de erro em nível de página
- Toast notifications para erros de usuário
- Console.error para erros de desenvolvimento
- Sentry/LogRocket para monitoramento produção

## Testing
- Jest + React Testing Library
- Testes unitários obrigatórios para utils
- Testes integração para componentes complexos
- E2E com Playwright para fluxos críticos

## Performance
- Lazy loading para rotas
- React.memo para componentes pesados
- useMemo/useCallback quando apropriado
- Bundle analysis mensal
```

### Template Python FastAPI

```markdown
# Projeto: API Python FastAPI

## Configuração do Ambiente  
- Python: >= 3.10
- Package manager: poetry
- FastAPI: ^0.104.0
- Database: PostgreSQL + SQLAlchemy
- Cache: Redis

## Estrutura de Projeto
```
app/
├── api/              # Rotas e endpoints
│   ├── v1/           # Versionamento API
│   └── dependencies/ # Dependências injetáveis
├── core/             # Configuração central
├── models/           # Modelos SQLAlchemy
├── schemas/          # Pydantic schemas  
├── services/         # Lógica de negócio
├── utils/            # Funções utilitárias
└── tests/            # Testes automatizados
```

## Convenções de Código
- Arquivos: snake_case
- Classes: PascalCase
- Funções/variáveis: snake_case
- Constantes: UPPER_SNAKE_CASE
- Pydantic models: PascalCase

## Database
- SQLAlchemy ORM com async support
- Migrations com Alembic
- Connection pooling configurado
- Read replicas para queries pesadas

## API Design
- Versionamento via path (/api/v1/)
- OpenAPI documentation automática
- Pydantic para validação entrada/saída
- HTTP status codes semânticamente corretos

## Authentication & Authorization
- JWT tokens com refresh mechanism
- Role-based access control (RBAC)
- Rate limiting per endpoint
- API key authentication para serviços

## Error Handling
- Exception handlers customizados
- Logs estruturados com correlation IDs
- Graceful degradation para dependências externas
- Circuit breaker para APIs terceiros

## Testing
- pytest com async support
- Factory Boy para mock data
- TestContainers para testes integração
- Coverage mínimo: 85%

## Performance & Monitoring
- Async/await em todas I/O operations
- Connection pooling database/Redis
- APM com New Relic ou Datadog
- Health checks em /health endpoint
```

### Template DevOps Kubernetes

```markdown
# Projeto: Infrastructure Kubernetes

## Stack Tecnológico
- Kubernetes: >= 1.25
- Helm: ^3.10.0  
- ArgoCD: GitOps deployment
- Prometheus + Grafana: Monitoring
- ELK Stack: Logging

## Estrutura de Repositório
```
k8s/
├── base/             # Configurações base
├── environments/     # Overlays por ambiente
│   ├── development/
│   ├── staging/
│   └── production/
├── helm-charts/      # Charts customizados
└── monitoring/       # Dashboards e alertas
```

## Namespace Strategy
- Isolamento por ambiente e aplicação
- Resource quotas definidas
- Network policies restritivas
- Service mesh (Istio) para comunicação

## Deployment Strategy
- Blue/Green deployments
- Rollback automático em caso falha
- Health checks obrigatórios
- Resource limits/requests sempre definidos

## Security
- Pod Security Standards enforced
- Secrets management com External Secrets Operator
- Image scanning obrigatório
- RBAC granular por namespace

## Monitoring & Alerting
- SLIs/SLOs definidos por serviço
- Alertas baseados em error budget
- Dashboards padronizados
- Incident response playbooks

## Backup & Disaster Recovery
- Velero para backup cluster
- Database backups automatizados
- Cross-region replication
- Recovery time objectives documentados
```

## Protocolos de Troubleshooting

### Diagnóstico Sistemático

```markdown
## Fluxo de Troubleshooting

### 1. Coleta de Informações
- Versão Gemini CLI: `gemini --version`
- Sistema operacional e versão
- Configuração MCP: `/mcp list`
- Contexto atual: `/memory show`
- Logs recentes: `tail -n 50 ~/.gemini/logs/gemini.log`

### 2. Problemas Comuns

#### Authentication Issues
```bash
# Verificar configuração
gemini auth status

# Renovar token  
gemini auth login

# Testar conexão
gemini models list
```

#### Memory Problems
```bash
# Monitor uso RAM
ps aux | grep gemini

# Limpar cache
/memory refresh
/cache clear

# Restart com configuração limpa
gemini reset --hard
```

#### MCP Server Issues
```bash
# Testar conectividade MCP
/mcp test server_name

# Restart servidores
/mcp restart

# Debug comunicação
/mcp debug server_name
```

### 3. Recovery Procedures

#### Corrupção de Contexto
1. Backup contexto atual: `/memory export backup_$(date +%s).json`
2. Reset contexto: `/memory clear`  
3. Recarregar GEMINI.md: `/memory reload`
4. Testar funcionalidade básica
5. Restaurar configurações específicas

#### Session Corruption  
1. Salvar trabalho atual
2. Encerrar sessão: `Ctrl+C` ou `/exit`
3. Limpar cache temporário: `rm -rf ~/.gemini/tmp/*`
4. Reiniciar com configuração fresca
5. Verificar integridade dos arquivos projeto
```

### Debugging Avançado

```markdown
## Debug Mode Ativado

### Logs Detalhados
- Ative modo verbose: `gemini --debug`
- Monitore logs em tempo real: `tail -f ~/.gemini/logs/debug.log`
- Filtre por tipo: `grep -i "error\|warning" ~/.gemini/logs/debug.log`

### Network Debugging  
- Trace requests: `gemini --trace-requests`
- Monitor bandwidth: `iftop -i eth0`
- Test connectivity: `telnet api.gemini.com 443`

### Performance Profiling
- Memory usage: `gemini --profile-memory`
- CPU profiling: `gemini --profile-cpu` 
- I/O monitoring: `iostat -x 1`

### Configuration Validation
- Syntax check: `gemini config validate`
- Test MCP integration: `gemini mcp test-all`
- Benchmark performance: `gemini benchmark --iterations 10`
```

## Boas Práticas Avançadas

### Estrutura de Projeto Enterprise

```markdown
# Enterprise Project Structure

## Configuração Multi-Ambiente
```
.gemini/
├── environments/
│   ├── development.md    # Config desenvolvimento
│   ├── staging.md        # Config homologação  
│   └── production.md     # Config produção
├── templates/
│   ├── react-ts.md       # Template React TypeScript
│   ├── python-api.md     # Template Python API
│   └── devops-k8s.md     # Template DevOps
└── shared/
    ├── security.md       # Regras segurança
    ├── testing.md        # Padrões teste
    └── monitoring.md     # Observabilidade
```

## Team Collaboration
- Shared GEMINI.md em repositório git
- Code review obrigatório para mudanças
- Documentação de decisões arquiteturais  
- Onboarding checklist para novos membros

## Quality Gates
- Lint rules enforcement
- Security scanning obrigatório
- Performance benchmarks
- Accessibility compliance

## Incident Management
- Runbooks para cenários comuns
- Escalation procedures documentadas
- Post-mortem templates
- Continuous improvement process
```

### Otimização de Performance

```markdown
## Performance Optimization

### Context Management
- Mantenha GEMINI.md conciso (< 50KB)
- Use referências externas para documentação extensa
- Implemente cache para consultas frequentes
- Monitore uso de tokens

### Session Optimization
- Limite sessões a 100 comandos ou 2 horas
- Use checkpoints para salvar progresso
- Implemente auto-save para trabalho crítico
- Configure timeouts apropriados

### Resource Management  
- Monitor uso RAM/CPU continuamente
- Implemente circuit breakers para APIs externas
- Use connection pooling para databases
- Configure garbage collection adequadamente

### Caching Strategy
- Cache responses de APIs lentas
- Implemente TTL apropriado por tipo dados
- Use cache distribuído para teams
- Monitor hit/miss rates
```

## Configurações de Segurança

### Hardening Configuration

```markdown
## Security Hardening

### Environment Isolation
- Use containers/sandboxes sempre que possível
- Separate secrets from configuration files
- Implement principle of least privilege
- Regular security audits e penetration testing

### Data Protection
- Encrypt sensitive data at rest e in transit
- Implement proper backup encryption
- Use secure communication channels
- Regular vulnerability assessments

### Access Control
- Multi-factor authentication obrigatória
- Role-based access control granular
- Regular access reviews e cleanup
- Audit trails for all operations

### Incident Response
- Security incident response plan
- Automated threat detection
- Backup e disaster recovery procedures
- Regular security training para team
```

## Conclusão

Esta documentação fornece uma base sólida para configuração e uso profissional do Gemini CLI com arquivo GEMINI.md. As práticas aqui descritas foram compiladas a partir de experiências reais da comunidade, documentação oficial e análise de problemas reportados pelos usuários.

### Próximos Passos

1. Implemente as configurações básicas descritas
2. Customize os templates para seu contexto específico
3. Estabeleça rotinas de monitoramento e manutenção
4. Documente learnings e patterns específicos do projeto
5. Contribua com a comunidade compartilhando soluções

### Suporte e Recursos

- Documentação oficial: https://github.com/google-gemini/gemini-cli
- Community forum: Discussions no repositório GitHub
- Issues e bug reports: GitHub Issues tracker
- Feature requests: RFC process no repositório

---

*Esta documentação é mantida pela comunidade e atualizada regularmente. Contribuições são sempre bem-vindas.*