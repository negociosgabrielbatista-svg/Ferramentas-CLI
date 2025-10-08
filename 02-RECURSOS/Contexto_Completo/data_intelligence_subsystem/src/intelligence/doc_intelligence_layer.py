"""
Documentation Intelligence Layer
Sistema de inteligência para busca e recuperação contextual de documentação
Inspirado no database_intelligence_layer.py do justmove_agent_data
"""

import sqlite3
import json
import logging
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocIntelligenceLayer:
    """
    Camada de inteligência que entende a estrutura do banco de documentação
    e fornece contexto semântico para agentes de desenvolvimento
    """

    def __init__(self, db_path: str = "dis_data/documentation.db"):
        """
        Inicializa a Intelligence Layer

        Args:
            db_path: Caminho para o banco de dados
        """
        self.db_path = Path(db_path)

        if not self.db_path.exists():
            raise FileNotFoundError(
                f"Banco de dados não encontrado: {db_path}\n"
                "Execute primeiro: python src/database_schema.py"
            )

        self.conn = sqlite3.connect(str(self.db_path))
        self.cursor = self.conn.cursor()

        # Mapa de conhecimento das ferramentas
        self.tool_intelligence = self._build_tool_intelligence()

        # Popular keyword mapping se necessário
        self._ensure_keyword_mapping()

    def _build_tool_intelligence(self) -> Dict:
        """
        Constrói mapa de conhecimento sobre cada ferramenta/framework
        """

        return {
            'langchain': {
                'priority': 10,
                'description': 'Framework para construção de aplicações com LLMs',
                'use_cases': ['rag', 'chains', 'agents', 'memory', 'retrievers'],
                'key_concepts': ['chains', 'retrievers', 'prompts', 'memory', 'callbacks'],
                'when_to_consult': 'Para RAG, chains, retrievers, e integrações com LLMs',
                'related_tools': ['langgraph', 'openai', 'anthropic']
            },

            'langgraph': {
                'priority': 10,
                'description': 'Framework para orquestração de agentes com grafos',
                'use_cases': ['multi_agent', 'workflows', 'state_management', 'orchestration'],
                'key_concepts': ['StateGraph', 'nodes', 'edges', 'checkpoints', 'persistence'],
                'when_to_consult': 'Para sistemas multi-agente, workflows complexos, state management',
                'related_tools': ['langchain', 'langsmith']
            },

            'pydantic': {
                'priority': 9,
                'description': 'Validação de dados e schemas em Python',
                'use_cases': ['validation', 'schemas', 'type_safety', 'data_modeling'],
                'key_concepts': ['BaseModel', 'Field', 'validators', 'serialization'],
                'when_to_consult': 'Para validação de dados, schemas estruturados, type safety',
                'related_tools': ['python', 'fastapi']
            },

            'chromadb': {
                'priority': 8,
                'description': 'Banco de dados vetorial para embeddings',
                'use_cases': ['vector_storage', 'embeddings', 'similarity_search', 'rag'],
                'key_concepts': ['collections', 'embeddings', 'queries', 'metadata'],
                'when_to_consult': 'Para armazenamento vetorial, busca por similaridade, RAG',
                'related_tools': ['langchain', 'openai']
            },

            'google-generativeai': {
                'priority': 9,
                'description': 'SDK do Google para Gemini API',
                'use_cases': ['gemini_api', 'embeddings', 'generation', 'multimodal'],
                'key_concepts': ['GenerativeModel', 'embeddings', 'safety_settings', 'streaming'],
                'when_to_consult': 'Para integração com Gemini, embeddings, geração de texto',
                'related_tools': ['langchain', 'openai']
            },

            'unstructured': {
                'priority': 7,
                'description': 'Biblioteca para extração de dados não estruturados',
                'use_cases': ['document_parsing', 'pdf', 'html', 'text_extraction'],
                'key_concepts': ['partitioners', 'elements', 'chunking', 'metadata'],
                'when_to_consult': 'Para parsing de documentos, extração de PDFs, HTML',
                'related_tools': ['langchain', 'beautifulsoup']
            }
        }

    def _ensure_keyword_mapping(self):
        """
        Garante que o mapeamento de keywords existe e está populado
        """

        # Verificar se já existe
        self.cursor.execute("SELECT COUNT(*) FROM documentation_keywords")
        count = self.cursor.fetchone()[0]

        if count > 0:
            logger.debug(f"Keyword mapping já existe: {count} keywords")
            return

        logger.info("Populando keyword mapping...")

        # Mapeamentos de keywords para ferramentas e tipos de conteúdo
        mappings = [
            # LangChain
            ('chain', 'langchain', 'concept', 'technical_concepts', 0.9),
            ('retriever', 'langchain', 'concept', 'technical_concepts', 0.9),
            ('rag', 'langchain', 'concept', 'technical_concepts', 1.0),
            ('memory', 'langchain', 'concept', 'technical_concepts', 0.8),
            ('prompt', 'langchain', 'concept', 'technical_concepts', 0.9),
            ('callback', 'langchain', 'concept', 'technical_concepts', 0.7),

            # LangGraph
            ('stategraph', 'langgraph', 'concept', 'technical_concepts', 1.0),
            ('agent', 'langgraph', 'concept', 'technical_concepts', 0.9),
            ('workflow', 'langgraph', 'concept', 'technical_concepts', 0.9),
            ('node', 'langgraph', 'concept', 'technical_concepts', 0.8),
            ('edge', 'langgraph', 'concept', 'technical_concepts', 0.8),
            ('checkpoint', 'langgraph', 'concept', 'technical_concepts', 0.9),
            ('persistence', 'langgraph', 'concept', 'technical_concepts', 0.8),

            # Pydantic
            ('basemodel', 'pydantic', 'api_reference', 'api_reference', 1.0),
            ('validation', 'pydantic', 'concept', 'technical_concepts', 0.9),
            ('schema', 'pydantic', 'concept', 'technical_concepts', 0.9),
            ('field', 'pydantic', 'api_reference', 'api_reference', 0.8),

            # ChromaDB
            ('vector', 'chromadb', 'concept', 'technical_concepts', 0.9),
            ('embedding', 'chromadb', 'concept', 'technical_concepts', 1.0),
            ('collection', 'chromadb', 'api_reference', 'api_reference', 0.9),
            ('similarity', 'chromadb', 'concept', 'technical_concepts', 0.8),

            # Google GenAI
            ('gemini', 'google-generativeai', 'concept', 'technical_concepts', 1.0),
            ('generativemodel', 'google-generativeai', 'api_reference', 'api_reference', 1.0),
            ('text-embedding', 'google-generativeai', 'api_reference', 'api_reference', 0.9),

            # Unstructured
            ('partition', 'unstructured', 'api_reference', 'api_reference', 0.9),
            ('element', 'unstructured', 'concept', 'technical_concepts', 0.8),
            ('chunking', 'unstructured', 'concept', 'technical_concepts', 0.9),

            # Genéricos
            ('how to', 'general', 'howto', 'howtos_tutorials', 0.8),
            ('tutorial', 'general', 'tutorial', 'howtos_tutorials', 0.9),
            ('example', 'general', 'example', 'code_samples', 0.8),
            ('pattern', 'general', 'pattern', 'design_patterns', 0.9),
        ]

        self.cursor.executemany(
            """INSERT INTO documentation_keywords
               (keyword, tool_name, content_type, table_target, confidence)
               VALUES (?, ?, ?, ?, ?)""",
            mappings
        )

        self.conn.commit()
        logger.info(f"✅ Keyword mapping populado: {len(mappings)} keywords")

    def get_phase_context(self,
                          phase: str,
                          tools: List[str] = None,
                          include_types: List[str] = None,
                          max_results: int = 10) -> Dict:
        """
        Retorna contexto completo para uma fase de desenvolvimento do DISA

        Args:
            phase: Nome da fase (e.g., "embedding_module", "agent_orchestrator")
            tools: Lista de ferramentas relevantes
            include_types: Tipos de conteúdo a incluir
            max_results: Máximo de resultados por tipo

        Returns:
            Dicionário com contexto estruturado
        """

        logger.info(f"Construindo contexto para fase: {phase}")

        context = {
            'phase': phase,
            'tools_consulted': tools or [],
            'timestamp': datetime.now().isoformat(),
            'content': {
                'concepts': [],
                'howtos': [],
                'code_samples': [],
                'api_references': [],
                'patterns': []
            },
            'summary': '',
            'recommended_approach': ''
        }

        # Se tools não especificado, inferir da fase
        if not tools:
            tools = self._infer_tools_from_phase(phase)
            context['tools_consulted'] = tools

        # Inferir keywords da fase
        keywords = self._infer_keywords_from_phase(phase)

        # Se tipos não especificados, incluir todos relevantes
        if not include_types:
            include_types = ['concept', 'howto', 'code_sample', 'api_reference', 'pattern']

        # Buscar conceitos
        if 'concept' in include_types:
            concepts = self._search_concepts(tools, keywords, max_results)
            context['content']['concepts'] = concepts

        # Buscar how-tos
        if 'howto' in include_types:
            howtos = self._search_howtos(tools, keywords, max_results)
            context['content']['howtos'] = howtos

        # Buscar code samples
        if 'code_sample' in include_types:
            samples = self._search_code_samples(tools, keywords, max_results)
            context['content']['code_samples'] = samples

        # Buscar API references
        if 'api_reference' in include_types:
            apis = self._search_api_references(tools, keywords, max_results)
            context['content']['api_references'] = apis

        # Buscar patterns
        if 'pattern' in include_types:
            patterns = self._search_patterns(tools, keywords, max_results)
            context['content']['patterns'] = patterns

        # Gerar summary
        context['summary'] = self._generate_context_summary(context)

        return context

    def _infer_tools_from_phase(self, phase: str) -> List[str]:
        """
        Infere ferramentas relevantes baseado no nome da fase
        """

        phase_lower = phase.lower()
        tools = []

        # Mapeamento de palavras-chave para ferramentas
        mappings = {
            'embedding': ['google-generativeai', 'langchain', 'chromadb'],
            'vector': ['chromadb', 'langchain'],
            'agent': ['langgraph', 'langchain'],
            'orchestr': ['langgraph', 'langchain'],
            'validation': ['pydantic'],
            'schema': ['pydantic'],
            'parsing': ['unstructured', 'langchain'],
            'rag': ['langchain', 'chromadb'],
            'retriev': ['langchain', 'chromadb'],
        }

        for keyword, related_tools in mappings.items():
            if keyword in phase_lower:
                tools.extend(related_tools)

        # Deduplicate e retornar
        return list(set(tools)) if tools else ['langchain', 'langgraph']

    def _infer_keywords_from_phase(self, phase: str) -> List[str]:
        """
        Infere keywords da fase.
        """
        return phase.lower().replace('_', ' ').split()

    def _search_concepts(self, tools: List[str], keywords: List[str], limit: int) -> List[Dict]:
        """Busca conceitos técnicos relevantes"""

        results = []
        placeholders = ', '.join('?' for _ in tools)
        
        for keyword in keywords:
            query = f"""
                SELECT
                    tc.concept_name,
                    tc.concept_category,
                    tc.definition,
                    tc.use_cases,
                    tc.importance,
                    dc.title,
                    ds.tool_name
                FROM technical_concepts tc
                JOIN documentation_content dc ON tc.doc_content_id = dc.id
                JOIN documentation_sources ds ON dc.source_id = ds.id
                WHERE ds.tool_name IN ({placeholders})
                AND (
                    LOWER(tc.concept_name) LIKE ?
                    OR LOWER(tc.definition) LIKE ?
                    OR LOWER(tc.use_cases) LIKE ?
                )
                ORDER BY tc.importance DESC, dc.importance_score DESC
                LIMIT ?
            """
            
            params = tools + [f'%{keyword}%', f'%{keyword}%', f'%{keyword}%', limit]
            self.cursor.execute(query, params)

            for row in self.cursor.fetchall():
                results.append({
                    'concept_name': row[0],
                    'category': row[1],
                    'definition': row[2],
                    'use_cases': row[3],
                    'importance': row[4],
                    'source_document': row[5],
                    'tool': row[6]
                })

        unique_results = {res['concept_name']: res for res in results}.values()
        return list(unique_results)[:limit]

    def _search_howtos(self, tools: List[str], keywords: List[str], limit: int) -> List[Dict]:
        """Busca how-tos e tutoriais relevantes"""

        results = []
        placeholders = ', '.join('?' for _ in tools)

        for keyword in keywords:
            query = f"""
                SELECT
                    ht.tutorial_title,
                    ht.tutorial_type,
                    ht.objective,
                    ht.steps,
                    ht.difficulty_level,
                    ht.estimated_time,
                    dc.title,
                    ds.tool_name
                FROM howtos_tutorials ht
                JOIN documentation_content dc ON ht.doc_content_id = dc.id
                JOIN documentation_sources ds ON dc.source_id = ds.id
                WHERE ds.tool_name IN ({placeholders})
                AND (
                    LOWER(ht.tutorial_title) LIKE ?
                    OR LOWER(ht.objective) LIKE ?
                )
                ORDER BY dc.importance_score DESC
                LIMIT ?
            """
            
            params = tools + [f'%{keyword}%', f'%{keyword}%', limit]
            self.cursor.execute(query, params)

            for row in self.cursor.fetchall():
                results.append({
                    'title': row[0],
                    'type': row[1],
                    'objective': row[2],
                    'steps': json.loads(row[3]) if row[3] else [],
                    'difficulty': row[4],
                    'time': row[5],
                    'source_document': row[6],
                    'tool': row[7]
                })

        unique_results = {res['title']: res for res in results}.values()
        return list(unique_results)[:limit]

    def _search_code_samples(self, tools: List[str], keywords: List[str], limit: int) -> List[Dict]:
        """Busca code samples relevantes"""

        results = []
        placeholders = ', '.join('?' for _ in tools)

        for keyword in keywords:
            query = f"""
                SELECT
                    cs.sample_title,
                    cs.programming_language,
                    cs.code_snippet,
                    cs.explanation,
                    cs.context,
                    cs.complexity_level,
                    dc.title,
                    ds.tool_name
                FROM code_samples cs
                JOIN documentation_content dc ON cs.doc_content_id = dc.id
                JOIN documentation_sources ds ON dc.source_id = ds.id
                WHERE ds.tool_name IN ({placeholders})
                AND (
                    LOWER(cs.sample_title) LIKE ?
                    OR LOWER(cs.explanation) LIKE ?
                    OR LOWER(cs.context) LIKE ?
                )
                ORDER BY dc.importance_score DESC
                LIMIT ?
            """
            
            params = tools + [f'%{keyword}%', f'%{keyword}%', f'%{keyword}%', limit]
            self.cursor.execute(query, params)

            for row in self.cursor.fetchall():
                results.append({
                    'title': row[0],
                    'language': row[1],
                    'code': row[2],
                    'explanation': row[3],
                    'context': row[4],
                    'complexity': row[5],
                    'source_document': row[6],
                    'tool': row[7]
                })

        unique_results = {res['title']: res for res in results}.values()
        return list(unique_results)[:limit]

    def _search_api_references(self, tools: List[str], keywords: List[str], limit: int) -> List[Dict]:
        """Busca referências de API"""

        results = []
        placeholders = ', '.join('?' for _ in tools)

        for keyword in keywords:
            query = f"""
                SELECT
                    ar.api_name,
                    ar.api_type,
                    ar.signature,
                    ar.description,
                    ar.usage_example,
                    dc.title,
                    ds.tool_name
                FROM api_reference ar
                JOIN documentation_content dc ON ar.doc_content_id = dc.id
                JOIN documentation_sources ds ON dc.source_id = ds.id
                WHERE ds.tool_name IN ({placeholders})
                AND (
                    LOWER(ar.api_name) LIKE ?
                    OR LOWER(ar.description) LIKE ?
                )
                ORDER BY dc.importance_score DESC
                LIMIT ?
            """
            
            params = tools + [f'%{keyword}%', f'%{keyword}%', limit]
            self.cursor.execute(query, params)

            for row in self.cursor.fetchall():
                results.append({
                    'name': row[0],
                    'type': row[1],
                    'signature': row[2],
                    'description': row[3],
                    'example': row[4],
                    'source_document': row[5],
                    'tool': row[6]
                })

        unique_results = {res['name']: res for res in results}.values()
        return list(unique_results)[:limit]

    def _search_patterns(self, tools: List[str], keywords: List[str], limit: int) -> List[Dict]:
        """Busca design patterns"""

        results = []
        placeholders = ', '.join('?' for _ in tools)

        for keyword in keywords:
            query = f"""
                SELECT
                    dp.pattern_name,
                    dp.pattern_type,
                    dp.problem_statement,
                    dp.solution,
                    dp.when_to_use,
                    dc.title,
                    ds.tool_name
                FROM design_patterns dp
                JOIN documentation_content dc ON dp.doc_content_id = dc.id
                JOIN documentation_sources ds ON dc.source_id = ds.id
                WHERE ds.tool_name IN ({placeholders})
                AND (
                    LOWER(dp.pattern_name) LIKE ?
                    OR LOWER(dp.problem_statement) LIKE ?
                )
                ORDER BY dc.importance_score DESC
                LIMIT ?
            """
            
            params = tools + [f'%{keyword}%', f'%{keyword}%', limit]
            self.cursor.execute(query, params)

            for row in self.cursor.fetchall():
                results.append({
                    'name': row[0],
                    'type': row[1],
                    'problem': row[2],
                    'solution': row[3],
                    'when_to_use': row[4],
                    'source_document': row[5],
                    'tool': row[6]
                })

        unique_results = {res['name']: res for res in results}.values()
        return list(unique_results)[:limit]

    def _generate_context_summary(self, context: Dict) -> str:
        """Gera resumo do contexto"""

        summary_parts = []

        summary_parts.append(f"Contexto para fase: {context['phase']}")
        summary_parts.append(f"Ferramentas consultadas: {', '.join(context['tools_consulted'])}")

        content = context['content']
        summary_parts.append(f"\nConteúdo encontrado:")
        summary_parts.append(f"  - {len(content['concepts'])} conceitos técnicos")
        summary_parts.append(f"  - {len(content['howtos'])} how-tos/tutoriais")
        summary_parts.append(f"  - {len(content['code_samples'])} code samples")
        summary_parts.append(f"  - {len(content['api_references'])} APIs")
        summary_parts.append(f"  - {len(content['patterns'])} design patterns")

        return '\n'.join(summary_parts)

    def get_statistics(self) -> Dict:
        """Retorna estatísticas do banco de documentação"""

        stats = {}

        # Total de sources
        self.cursor.execute("SELECT COUNT(*) FROM documentation_sources")
        stats['total_sources'] = self.cursor.fetchone()[0]

        # Total de documentos por tipo
        self.cursor.execute("""
            SELECT content_type, COUNT(*)
            FROM documentation_content
            GROUP BY content_type
        """)
        stats['documents_by_type'] = dict(self.cursor.fetchall())

        # Total de conceitos
        self.cursor.execute("SELECT COUNT(*) FROM technical_concepts")
        stats['total_concepts'] = self.cursor.fetchone()[0]

        # Total de code samples
        self.cursor.execute("SELECT COUNT(*) FROM code_samples")
        stats['total_code_samples'] = self.cursor.fetchone()[0]

        # Total de how-tos
        self.cursor.execute("SELECT COUNT(*) FROM howtos_tutorials")
        stats['total_howtos'] = self.cursor.fetchone()[0]

        return stats

    def close(self):
        """Fecha conexão com banco"""
        if self.conn:
            self.conn.close()


def main():
    """Teste da Intelligence Layer"""

    print("="*80)
    print("DOCUMENTATION INTELLIGENCE LAYER - TESTE")
    print("="*80)

    try:
        # Inicializar
        intel = DocIntelligenceLayer()

        # Estatísticas
        print("\n📊 Estatísticas do Banco:")
        stats = intel.get_statistics()
        for key, value in stats.items():
            print(f"  {key}: {value}")

        # Teste de contexto
        print("\n" + "="*80)
        print("TESTE: Obter contexto para fase 'embedding_module'")
        print("="*80)

        context = intel.get_phase_context(
            phase="embedding_module",
            tools=['google-generativeai', 'langchain'],
            max_results=3
        )

        print(f"\n{context['summary']}")

        if context['content']['concepts']:
            print("\n💡 Conceitos encontrados:")
            for concept in context['content']['concepts'][:2]:
                print(f"  - {concept['concept_name']}: {concept['definition'][:100]}...")

        intel.close()

        print("\n" + "="*80)
        print("✅ TESTE CONCLUÍDO")
        print("="*80)

    except FileNotFoundError as e:
        print(f"\n❌ Erro: {e}")
        print("\nPrimeiro execute: python src/database_schema.py")


if __name__ == "__main__":
    main()
