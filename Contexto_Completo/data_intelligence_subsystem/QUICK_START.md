# DIS - Guia de Início Rápido (5 Minutos)

---

## 🚀 Setup em 3 Comandos

```bash
# 1. Navegar para o diretório
cd data_intelligence_subsystem

# 2. Ver estatísticas (banco já foi inicializado e processado!)
python dis_main.py stats

# 3. Obter contexto para uma fase
python dis_main.py context embedding_module
```

**Pronto! O sistema já está funcional com 177 documentos do LangGraph processados.**

---

## 📚 Processar Mais Documentações

```bash
# Processar LangChain
python dis_main.py process langchain

# Processar Pydantic
python dis_main.py process pydantic

# Processar ChromaDB
python dis_main.py process chromadb
```

---

## 💻 Uso Básico no Código

```python
# Consultar contexto para desenvolvimento
from intelligence.doc_intelligence_layer import DocIntelligenceLayer

intel = DocIntelligenceLayer('dis_data/documentation.db')

# Obter contexto para fase de embedding
context = intel.get_phase_context(
    phase='embedding_module',
    tools=['google-generativeai', 'langchain']
)

# Ver conceitos
for concept in context['content']['concepts']:
    print(f"{concept['concept_name']}: {concept['definition']}")

# Ver code samples
for sample in context['content']['code_samples']:
    print(f"\n{sample['title']}")
    print(sample['code'])

intel.close()
```

---

## 📖 Comandos Principais

| Comando | Descrição |
|---------|-----------|
| `python dis_main.py stats` | Ver estatísticas |
| `python dis_main.py list` | Listar documentações |
| `python dis_main.py process <tool>` | Processar docs |
| `python dis_main.py context <phase>` | Obter contexto |
| `python dis_main.py help` | Ajuda completa |

---

## 🎯 Workflow Recomendado

```
Para cada fase do DISA:

1. Consultar DIS
   python dis_main.py context <nome_da_fase>

2. Revisar contexto retornado
   - Conceitos
   - Code samples
   - APIs

3. Implementar usando o contexto

4. Documentar no IMPLEMENTATION_PLAN.md
```

---

## 📁 Documentação Completa

- **DIS_ARCHITECTURE.md** - Arquitetura detalhada
- **DIS_README.md** - Manual completo
- **GUIA_INTEGRACAO_DIS_DISA.md** - Como integrar
- **RESUMO_EXECUTIVO_DIS.md** - Visão geral

---

## ✅ Status

- ✅ Sistema instalado e funcional
- ✅ 177 docs do LangGraph processados
- ✅ Banco de dados com 4.2 MB
- ✅ Intelligence Layer operacional
- ✅ Pronto para uso!

---

**Próximo Passo:** Começar a usar o DIS no desenvolvimento do DISA!

```bash
python dis_main.py context <sua_fase_atual>
```
