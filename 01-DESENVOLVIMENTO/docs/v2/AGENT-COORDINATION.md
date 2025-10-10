# AGENT COORDINATION - V2.0 PROFESSIONAL

**Version:** 1.0.0
**Date:** 2025-10-10
**Status:** ACTIVE

---

## 🎯 PURPOSE

This document defines coordination protocols between **Claude Code** and **Gemini CLI** for V2.0 development, optimizing each AI's strengths and ensuring seamless handoffs.

---

## 🤖 AGENT STRENGTHS & RESPONSIBILITIES

### Claude Code - Elite System Architect

**BEST AT (High Priority for Claude):**
- ✅ **Structured Planning & Documentation**
  - Creating detailed specs, READMEs, guides
  - Architectural documentation (Mermaid diagrams, flowcharts)
  - API documentation, code comments

- ✅ **Python Code Generation**
  - Writing new Python modules from scratch
  - Implementing well-defined algorithms
  - Creating test suites (pytest)

- ✅ **File Operations**
  - Creating directory structures
  - Organizing project layouts
  - Moving/renaming files systematically

- ✅ **Git Operations**
  - Atomic commits with conventional commit format
  - Branch management (create, merge, rebase)
  - Tag creation and release management

- ✅ **Testing & Validation**
  - Writing unit tests, integration tests
  - Setting up CI/CD pipelines (GitHub Actions)
  - Coverage analysis and reporting

**DELEGATE TO GEMINI:**
- Large-scale refactoring (>500 lines)
- Complex performance optimization
- Deep debugging of runtime issues
- Data analysis & visualization
- Machine learning model training

---

### Gemini CLI - Performance Specialist

**BEST AT (High Priority for Gemini):**
- ✅ **Performance Optimization**
  - Profiling and bottleneck identification
  - Memory optimization
  - Algorithmic improvements

- ✅ **Large-Scale Refactoring**
  - Restructuring large codebases
  - Dependency updates
  - Breaking changes across multiple files

- ✅ **Complex Debugging**
  - Runtime error investigation
  - Race condition analysis
  - Memory leak detection

- ✅ **Data Analysis**
  - Performance metrics analysis
  - Log analysis at scale
  - Statistical analysis

**DELEGATE TO CLAUDE:**
- Creating new modules from scratch
- Writing comprehensive documentation
- Setting up CI/CD infrastructure
- Organizing directory structures
- Git workflow management

---

## 📋 PHASE DELEGATION MATRIX

### V2.0 Development Phases:

| Phase | Primary Agent | Support Agent | Rationale |
|-------|---------------|---------------|-----------|
| **Semana 0: Setup** | Claude | N/A | Structure, files, docs |
| **Semana 1-2: MCP Server** | Claude | Gemini | Claude: scaffold + tests, Gemini: optimize |
| **Semana 3-4: Semantic Search** | Claude | Gemini | Claude: ChromaDB setup, Gemini: query optimization |
| **Semana 5: Analytics Backend** | Claude | Gemini | Claude: FastAPI scaffold, Gemini: data pipeline |
| **Semana 6: Analytics Frontend** | Claude | N/A | React structure (defer complex to human) |
| **Semana 7: Learning + Memory** | Gemini | Claude | Gemini: ML algorithms, Claude: integration |
| **Semana 8: CI/CD + Docs** | Claude | N/A | Claude's strength area |

---

## 🔄 HANDOFF PROTOCOL

### When to Create Handoff

**Claude should handoff to Gemini when:**
1. ✅ Token usage > **150,000** (75% of 200k limit)
2. ✅ Task requires **performance optimization**
3. ✅ Task involves **large-scale refactoring** (>500 lines)
4. ✅ Encountering **complex runtime debugging**
5. ✅ End of Claude's strength area (e.g., after scaffolding, before optimization)

**Gemini should handoff to Claude when:**
1. ✅ New **documentation** needed
2. ✅ New **directory structure** required
3. ✅ **Git operations** needed (commits, branches, tags)
4. ✅ New **test suites** required
5. ✅ **CI/CD pipeline** changes needed

---

### Handoff Document Format

**Location:** `.ai-workspace/handoffs/`

**Filename:** `to_{agent}_{YYYYMMDD}_{HHMMSS}.md`

**Template:**

```markdown
# HANDOFF: {FROM_AGENT} → {TO_AGENT}

**Date:** {ISO_DATE}
**Priority:** [HIGH/MEDIUM/LOW]
**Phase:** Semana {X} - {PHASE_NAME}

## CONTEXT
{What was done up to this point}

## COMPLETED TASKS
- [x] Task 1 (Commit SHA: abc123)
- [x] Task 2 (Commit SHA: def456)

## REMAINING TASKS
- [ ] Task 3 (detailed description)
- [ ] Task 4 (detailed description)

## FILES MODIFIED
- file1.py (changes: ...)
- file2.py (changes: ...)

## CURRENT STATE
- Branch: {branch_name}
- Last commit: {commit_sha}
- Tests passing: {yes/no}
- Coverage: {percentage}

## NEXT STEPS
1. {Specific action 1}
2. {Specific action 2}

## CRITICAL CONTEXT
{Any important information the receiving agent MUST know}

## QUESTIONS/BLOCKERS
{Any open questions or blockers}

## TOKENS USED
{Current token count}
```

---

### Handoff Checklist

**Before creating handoff:**
- [ ] All work committed and pushed
- [ ] Tests passing (if applicable)
- [ ] Documentation updated for completed work
- [ ] Clear description of next steps
- [ ] All context needed is included

**After receiving handoff:**
- [ ] Read entire handoff document
- [ ] Verify current state (git status, tests)
- [ ] Understand remaining tasks
- [ ] Ask clarifying questions if needed
- [ ] Move handoff to `completed/` when done

---

## 🎯 DECISION TREE

### "Should I do this task or delegate?"

```
┌─ Task Type? ─────────────────────────────┐
│                                          │
├─ New Python module from scratch         │ → Claude
├─ Documentation / README / Guide         │ → Claude
├─ Directory structure / File organization│ → Claude
├─ Git operations (commit, branch, tag)   │ → Claude
├─ Testing (unit, integration, E2E)       │ → Claude
├─ CI/CD setup (GitHub Actions)           │ → Claude
│                                          │
├─ Performance optimization               │ → Gemini
├─ Large refactoring (>500 lines)         │ → Gemini
├─ Complex debugging (runtime errors)     │ → Gemini
├─ Data analysis / visualization          │ → Gemini
├─ ML model training                      │ → Gemini
│                                          │
└───────────────────────────────────────────┘
```

---

## 📊 TOKEN MANAGEMENT

### Token Budget Per Phase

| Phase | Estimated Tokens | Buffer | Max Tokens |
|-------|------------------|--------|------------|
| Semana 0 | 40k | 10k | 50k |
| Semana 1-2 | 120k | 30k | 150k |
| Semana 3-4 | 120k | 30k | 150k |
| Semana 5 | 60k | 15k | 75k |
| Semana 6 | 60k | 15k | 75k |
| Semana 7 | 80k | 20k | 100k |
| Semana 8 | 60k | 15k | 75k |

### Monitoring Strategy

**Claude Code:**
- Check token usage after each major task
- Create handoff at 150k tokens (75% of 200k)
- Include current token count in handoff

**Gemini CLI:**
- Similar monitoring based on Gemini's limits
- Handoff to Claude before hitting limit

---

## 🚀 COLLABORATION EXAMPLES

### Example 1: MCP Server Development

**Phase:** Semana 1-2

**Claude's Work (First 80k tokens):**
1. Create `src/mcp/` directory structure
2. Write `server.py` scaffold (FastAPI + WebSocket)
3. Write `protocol.py` (JSON-RPC handlers)
4. Write `tests/mcp/test_server.py`
5. Write comprehensive documentation
6. Setup CI for MCP tests

**→ Handoff to Gemini (token limit approaching)**

**Gemini's Work:**
7. Optimize WebSocket connection handling
8. Profile server performance
9. Optimize JSON-RPC message parsing
10. Load testing and bottleneck identification

**→ Handoff back to Claude**

**Claude's Final Work:**
11. Update documentation with performance notes
12. Create final commit and push
13. Create PR with comprehensive description

---

### Example 2: Semantic Search Implementation

**Phase:** Semana 3-4

**Claude's Work:**
1. Setup ChromaDB structure
2. Write `semantic_engine.py` scaffold
3. Write embedding generation logic
4. Write `tests/search/test_semantic.py`
5. Document API and usage

**→ Handoff to Gemini**

**Gemini's Work:**
6. Optimize embedding generation (batching, caching)
7. Optimize query performance
8. Analyze and improve ranking algorithm
9. Performance benchmarking

**→ Handoff back to Claude**

**Claude's Final Work:**
10. Integrate optimized code into analisador_projeto.py
11. Update documentation
12. Final tests and commit

---

## 📝 BEST PRACTICES

### For Both Agents:

1. **Atomic Commits:** One logical change per commit
2. **Clear Messages:** Follow conventional commits format
3. **Document Changes:** Update relevant docs immediately
4. **Test Before Handoff:** Ensure tests pass before handing off
5. **Context is King:** Provide complete context in handoffs

### For Claude:

1. **Leverage File Ops:** Use Read, Write, Edit tools extensively
2. **Structure First:** Create organization before implementation
3. **Document Everything:** Write docs as you code
4. **Test Driven:** Write tests alongside or before implementation

### For Gemini:

1. **Profile First:** Always measure before optimizing
2. **Data-Driven:** Use metrics to guide decisions
3. **Preserve Tests:** Keep Claude's tests passing
4. **Document Optimizations:** Explain what and why

---

## ✅ SUCCESS CRITERIA

**Effective coordination achieved when:**
- [ ] No redundant work (clear delegation)
- [ ] Handoffs are smooth (complete context)
- [ ] Each agent works in their strength zone
- [ ] Token usage is optimized
- [ ] Quality remains high throughout

---

**Created by:** Claude Code (Elite System Architect)
**Last Updated:** 2025-10-10
**Next Review:** After Semana 2 completion

---

**Note:** This is a living document. Update based on learnings from each phase.
