"""
Documentation Intelligence System (DIS) - Sistema Principal
Ponto de entrada unificado para processamento de documentação técnica

Inspirado em: justmove_agent_data/main.py
"""

import sys
import sqlite3
import logging
import json
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime
import subprocess

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from database_schema import DocumentationDatabaseSchema
from extractors.markdown_extractor import MarkdownExtractor
from intelligence.doc_intelligence_layer import DocIntelligenceLayer

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


class DocumentationIntelligenceSystem:
    """
    Sistema principal de inteligência de documentação
    """

    def __init__(self, db_path: str = "dis_data/documentation.db"):
        """
        Inicializa o DIS

        Args:
            db_path: Caminho para o banco de dados
        """
        self.db_path = Path(db_path)
        self.schema_manager = DocumentationDatabaseSchema(str(db_path))
        self.conn = None
        self.cursor = None

        # Garantir que banco existe
        if not self.db_path.exists():
            logger.info("Banco de dados não existe. Inicializando...")
            self.schema_manager.initialize_database()

    def connect(self):
        """Conecta ao banco de dados"""
        self.conn = sqlite3.connect(str(self.db_path))
        self.cursor = self.conn.cursor()

    def disconnect(self):
        """Desconecta do banco"""
        if self.conn:
            self.conn.close()

    def process_documentation(self,
                             tool_name: str,
                             source_path: str,
                             version: str = "latest",
                             documentation_type: str = "framework") -> Dict:
        """
        Processa uma documentação completa

        Args:
            tool_name: Nome da ferramenta (langchain, langgraph, etc.)
            source_path: Caminho para a documentação
            version: Versão da documentação
            documentation_type: Tipo (framework, library, tool)

        Returns:
            Dicionário com estatísticas do processamento
        """

        logger.info("="*80)
        logger.info(f"PROCESSANDO DOCUMENTAÇÃO: {tool_name}")
        logger.info("="*80)

        self.connect()

        # 1. Registrar fonte
        source_id = self._register_source(
            tool_name=tool_name,
            version=version,
            local_path=source_path,
            documentation_type=documentation_type
        )

        logger.info(f"✅ Fonte registrada: ID {source_id}")

        # Atualizar status para 'processing'
        self.cursor.execute("""
            UPDATE documentation_sources
            SET status = 'processing'
            WHERE id = ?
        """, (source_id,))
        self.conn.commit()

        processed_files_paths = self._get_processed_files(source_id)
        logger.info(f"Encontrados {len(processed_files_paths)} arquivos já processados para esta fonte.")

        # 2. Descobrir arquivos
        source_path_obj = Path(source_path)
        if not source_path_obj.exists():
            logger.error(f"Caminho não encontrado: {source_path}")
            self.disconnect()
            return {'error': 'path_not_found'}

        # Determine file extensions to glob based on tool_name
        file_extensions = ["*.md"]
        if tool_name == "openpyxl":
            file_extensions.append("*.rst")
        # Add other tool-specific extensions here if needed

        all_files = []
        for ext in file_extensions:
            all_files.extend(list(source_path_obj.rglob(ext)))

        # Filter out directories and ensure unique files if multiple globs
        # (rglob can return directories if pattern matches, e.g., "docs/*")
        all_files = sorted(list(set([f for f in all_files if f.is_file()])))

        logger.info(f"📄 Encontrados {len(all_files)} arquivos para processamento ({', '.join(file_extensions)})")

        # 3. Processar arquivos
        extractor = MarkdownExtractor(source_id=source_id, tool_name=tool_name)

        stats = {
            'tool_name': tool_name,
            'source_id': source_id,
            'total_files': len(all_files), # Use all_files here
            'processed': 0,
            'skipped': 0,
            'errors': 0,
            'start_time': datetime.now()
        }

        for i, md_file in enumerate(all_files, 1): # Iterate over all_files
            file_relative_path = str(md_file.relative_to(source_path_obj))

            if file_relative_path in processed_files_paths:
                logger.debug(f"[{i}/{len(all_files)}] Pulando (já processado): {md_file.name}")
                stats['skipped'] += 1
                continue

            try:
                file_processing_start_time = datetime.now()
                # Extrair conteúdo
                data = extractor.extract(md_file)

                if data:
                    file_processing_end_time = datetime.now()
                    processing_duration = (file_processing_end_time - file_processing_start_time).total_seconds()
                    data['processing_duration_seconds'] = processing_duration

                    # Verificar duplicação por hash
                    if self._is_duplicate(data['content_hash']):
                        logger.debug(f"[{i}/{len(all_files)}] Duplicado: {md_file.name}")
                        stats['skipped'] += 1
                        # Registrar como processado mesmo que duplicado para evitar reprocessamento
                        self.cursor.execute("""
                            INSERT INTO processed_files (source_id, file_path)
                            VALUES (?, ?)
                        """, (source_id, file_relative_path))
                        self.conn.commit()
                        continue

                    # Salvar no banco
                    doc_content_id = self._save_documentation_content(data)
                    self._save_code_samples(doc_content_id, data.get('code_samples'))
                    self._save_howtos_tutorials(doc_content_id, data.get('howto_structure'))
                    self._save_api_references(doc_content_id, data.get('api_structure'))
                    self._save_technical_concepts(doc_content_id, data.get('concepts'))
                    self._save_design_patterns(doc_content_id, data.get('design_patterns'))
                    stats['processed'] += 1

                    # Registrar arquivo como processado
                    self.cursor.execute("""
                        INSERT INTO processed_files (source_id, file_path)
                        VALUES (?, ?)
                    """, (source_id, file_relative_path))
                    self.conn.commit()

                    if i % 10 == 0:
                        logger.info(f"Processados: {i}/{len(all_files)} arquivos")

                else:
                    stats['errors'] += 1

            except Exception as e:
                logger.error(f"Erro ao processar {md_file}: {e}")
                stats['errors'] += 1

        # 4. Atualizar total de arquivos na fonte
        self.cursor.execute("""
            UPDATE documentation_sources
            SET total_files = ?,
                status = ?
            WHERE id = ?
        """, (stats['processed'], 'completed' if stats['errors'] == 0 else 'failed', source_id))

        self.conn.commit()

        stats['end_time'] = datetime.now()
        stats['duration'] = (stats['end_time'] - stats['start_time']).total_seconds()

        self.disconnect()

        logger.info("="*80)
        logger.info("✅ PROCESSAMENTO CONCLUÍDO")
        logger.info(f"  Processados: {stats['processed']}")
        logger.info(f"  Duplicados: {stats['skipped']}")
        logger.info(f"  Erros: {stats['errors']}")
        logger.info(f"  Duração: {stats['duration']:.1f}s")
        logger.info("="*80)

        return stats

    def _register_source(self,
                        tool_name: str,
                        version: str,
                        local_path: str,
                        documentation_type: str) -> int:
        """Registra uma fonte de documentação"""

        # Verificar se já existe
        self.cursor.execute("""
            SELECT id, status FROM documentation_sources
            WHERE tool_name = ? AND version = ?
        """, (tool_name, version))

        existing = self.cursor.fetchone()

        if existing:
            source_id, status = existing
            if status == 'completed':
                logger.info(f"Fonte {tool_name} v{version} já processada. Pulando.")
                return source_id
            else:
                logger.info(f"Retomando processamento para fonte: {tool_name} v{version} (status: {status})")
                return source_id

        # Inserir nova fonte
        self.cursor.execute("""
            INSERT INTO documentation_sources
            (tool_name, version, local_path, documentation_type, language, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (tool_name, version, local_path, documentation_type, 'python', 'pending'))

        self.conn.commit()

        return self.cursor.lastrowid

    def _get_processed_files(self, source_id: int) -> set[str]:
        """Retorna um conjunto de caminhos de arquivos já processados para uma dada fonte."""
        self.cursor.execute("""
            SELECT file_path FROM processed_files
            WHERE source_id = ?
        """, (source_id,))
        return {row[0] for row in self.cursor.fetchall()}

    def _is_duplicate(self, content_hash: str) -> bool:
        """Verifica se conteúdo já existe pelo hash"""

        self.cursor.execute("""
            SELECT id FROM documentation_content
            WHERE content_hash = ?
        """, (content_hash,))

        return self.cursor.fetchone() is not None

    def _save_documentation_content(self, data: Dict) -> int:
        """Salva conteúdo de documentação no banco e retorna o ID"""

        self.cursor.execute("""
            INSERT INTO documentation_content
            (source_id, file_path, content_type, title, section_hierarchy,
             raw_content, cleaned_content, content_hash, importance_score, word_count, processing_duration_seconds)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data['source_id'],
            data['file_path'],
            data['content_type'],
            data['title'],
            data['section_hierarchy'],
            data['content'],
            data['cleaned_content'],
            data['content_hash'],
            data['importance_score'],
            data['word_count'],
            data.get('processing_duration_seconds')
        ))

        self.conn.commit()
        return self.cursor.lastrowid

    def _save_code_samples(self, doc_content_id: int, code_samples: List[Dict]):
        """Salva code samples no banco"""
        if not code_samples:
            return

        for sample in code_samples:
            self.cursor.execute("""
                INSERT INTO code_samples
                (doc_content_id, sample_title, programming_language, code_snippet, explanation, context, complexity_level)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                doc_content_id,
                f"Sample {sample['index']}",
                sample['language'],
                sample['code'],
                None,
                None,
                None
            ))
        self.conn.commit()

    def _save_howtos_tutorials(self, doc_content_id: int, howto_structure: Optional[Dict]):
        """Salva how-tos e tutoriais no banco"""
        if not howto_structure:
            return

        self.cursor.execute("""
            INSERT INTO howtos_tutorials
            (doc_content_id, tutorial_title, tutorial_type, objective, prerequisites, steps, expected_outcome, difficulty_level, estimated_time)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            doc_content_id,
            "How-to",
            "howto",
            howto_structure.get('objective'),
            json.dumps(howto_structure.get('prerequisites')),
            json.dumps(howto_structure.get('steps')),
            howto_structure.get('outcome'),
            None,
            None
        ))
        self.conn.commit()

    def _save_api_references(self, doc_content_id: int, api_structure: Optional[Dict]):
        """Salva api references no banco"""
        if not api_structure:
            return

        for api_name in api_structure.get('api_names', []):
            self.cursor.execute("""
                INSERT INTO api_reference
                (doc_content_id, api_type, api_name, signature, parameters, return_type, description, usage_example)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                doc_content_id,
                None,
                api_name,
                None,
                None,
                None,
                None,
                None
            ))
        self.conn.commit()

    def _save_technical_concepts(self, doc_content_id: int, concepts: List[Dict]):
        """Salva conceitos técnicos no banco"""
        if not concepts:
            return

        for concept in concepts:
            self.cursor.execute("""
                INSERT INTO technical_concepts
                (doc_content_id, concept_name, definition)
                VALUES (?, ?, ?)
            """, (
                doc_content_id,
                concept['concept_name'],
                concept['definition']
            ))
        self.conn.commit()

    def _save_design_patterns(self, doc_content_id: int, design_patterns: List[Dict]):
        """Salva design patterns no banco"""
        if not design_patterns:
            return

        for pattern in design_patterns:
            self.cursor.execute("""
                INSERT INTO design_patterns
                (doc_content_id, pattern_name, problem_statement, solution)
                VALUES (?, ?, ?, ?)
            """, (
                doc_content_id,
                pattern['pattern_name'],
                pattern['problem_statement'],
                pattern['solution']
            ))
        self.conn.commit()


    def check_for_pending_processes(self) -> List[Dict]:
        """Verifica se há processos de documentação pendentes ou em andamento."""
        self.connect()
        self.cursor.execute("""
            SELECT tool_name, id
            FROM documentation_sources
            WHERE status = 'pending' OR status = 'processing'
        """)
        pending_processes = [{'tool_name': row[0], 'id': row[1]} for row in self.cursor.fetchall()]
        self.disconnect()
        return pending_processes

    def _get_average_processing_time_per_file(self) -> float:
        """Calcula o tempo médio de processamento por arquivo."""
        self.connect()
        self.cursor.execute("""
            SELECT AVG(processing_duration_seconds) FROM documentation_content
            WHERE processing_duration_seconds IS NOT NULL AND processing_duration_seconds > 0
        """)
        avg_time = self.cursor.fetchone()[0]
        self.disconnect()
        return avg_time if avg_time is not None else 0.5 # Valor padrão se não houver dados

    def _get_total_expected_files(self) -> int:
        """Retorna o número total de arquivos de documentação que o sistema espera processar."""
        # Este valor é hardcoded com base na seção 10 do GEMINI.md/CLAUDE.md
        return 3498

    def get_processing_estimate(self) -> Dict:
        """Retorna estimativas de tempo para o processamento total."""
        stats = self.get_statistics() # Reutiliza o método get_statistics para obter total_documents
        total_expected_files = self._get_total_expected_files()
        processed_files = stats['total_documents']
        remaining_files = total_expected_files - processed_files
        average_time_per_file = self._get_average_processing_time_per_file()

        estimated_total_time = total_expected_files * average_time_per_file
        estimated_remaining_time = remaining_files * average_time_per_file

        return {
            'total_expected_files': total_expected_files,
            'processed_files': processed_files,
            'remaining_files': remaining_files,
            'average_time_per_file_seconds': average_time_per_file,
            'estimated_total_time_seconds': estimated_total_time,
            'estimated_remaining_time_seconds': estimated_remaining_time
        }

    def get_statistics(self) -> Dict:
        """Retorna estatísticas gerais do sistema"""

        self.connect()

        stats = {}

        # Total de fontes
        self.cursor.execute("SELECT COUNT(*) FROM documentation_sources")
        stats['total_sources'] = self.cursor.fetchone()[0]

        # Fontes por ferramenta
        self.cursor.execute("""
            SELECT tool_name, COUNT(*), SUM(total_files)
            FROM documentation_sources
            GROUP BY tool_name
        """)
        stats['by_tool'] = [
            {'tool': row[0], 'versions': row[1], 'files': row[2]}
            for row in self.cursor.fetchall()
        ]

        # Total de documentos
        self.cursor.execute("SELECT COUNT(*) FROM documentation_content")
        stats['total_documents'] = self.cursor.fetchone()[0]

        # Por tipo de conteúdo
        self.cursor.execute("""
            SELECT content_type, COUNT(*)
            FROM documentation_content
            GROUP BY content_type
        """)
        stats['by_content_type'] = dict(self.cursor.fetchall())

        # Documentos top (importância)
        self.cursor.execute("""
            SELECT dc.title, dc.importance_score, ds.tool_name
            FROM documentation_content dc
            JOIN documentation_sources ds ON dc.source_id = ds.id
            ORDER BY dc.importance_score DESC
            LIMIT 10
        """)
        stats['top_documents'] = [
            {'title': row[0], 'score': row[1], 'tool': row[2]}
            for row in self.cursor.fetchall()
        ]

        # Tamanho do banco
        stats['database_size_mb'] = self.db_path.stat().st_size / (1024 * 1024) if self.db_path.exists() else 0

        self.disconnect()

        return stats

    def get_phase_context(self, phase: str, tools: List[str] = None) -> Dict:
        """
        Obtém contexto para uma fase de desenvolvimento

        Args:
            phase: Nome da fase
            tools: Lista de ferramentas relevantes

        Returns:
            Contexto estruturado
        """

        intel = DocIntelligenceLayer(str(self.db_path))
        context = intel.get_phase_context(phase, tools)
        intel.close()

        return context


def show_help():
    """Mostra ajuda do sistema"""

    help_text = """
═══════════════════════════════════════════════════════════════════════════════
DOCUMENTATION INTELLIGENCE SYSTEM (DIS)
Sistema de Processamento de Documentação Técnica para Agentes LLM
═══════════════════════════════════════════════════════════════════════════════

COMANDOS DISPONÍVEIS:

  init              - Inicializa o banco de dados
  process <tool> [--resume] [--background] - Processa documentação de uma ferramenta (ou retoma, se --resume for explícito, e em segundo plano se --background for usado)
  stats             - Mostra estatísticas do sistema
  context <phase>   - Obtém contexto para uma fase de desenvolvimento
  list              - Lista documentações processadas
  help              - Mostra esta ajuda

EXEMPLOS:

  # Inicializar banco de dados
  python dis_main.py init

  # Processar documentação do LangGraph (o sistema perguntará se há pendências)
  # Para retomar explicitamente: python dis_main.py process langgraph --resume
  # Para retomar em segundo plano: python dis_main.py process langgraph --resume --background

  # Ver estatísticas
  python dis_main.py stats

  # Obter contexto para fase de embedding
  python dis_main.py context embedding_module

  # Listar documentações
  python dis_main.py list

═══════════════════════════════════════════════════════════════════════════════
"""

    print(help_text)


def cmd_init():
    """Comando: Inicializar banco de dados"""

    print("\n" + "="*80)
    print("INICIALIZANDO BANCO DE DADOS")
    print("="*80)

    schema = DocumentationDatabaseSchema()
    schema.reset_database()

    print("\n[OK] Banco de dados inicializado com sucesso!")


def cmd_process(tool_name: str, resume: bool = False, background: bool = False):
    """Comando: Processar documentação"""

    # Mapeamento de ferramentas para caminhos
    tool_paths = {
        'langgraph': 'docs/langgraph_docs',
        'langchain': 'docs/langchain_docs',
        'pydantic': 'docs/pydantic_docs',
        'chromadb': 'docs/chromadb_docs',
        'langsmith': 'docs/langsmith_docs',
        'google-genai': 'docs/google_genai_docs',
        'python-docx': 'docs/python-docx_docs',
        'pypdf2': 'docs/pypdf2_docs',
        'openpyxl': 'docs/openpyxl_docs',
        'pandas': 'docs/pandas_docs',
        'unstructured': 'docs/unstructured_docs',
        'anthropic': 'docs/anthropic_docs',
        'openai': 'docs/openai_docs',
        'claude-code': 'docs/claude_code_docs',
        'gemini-cli': 'docs/gemini_cli_docs',
        'llamaindex': 'docs/llamaindex_docs',
        'sentence-transformers': 'docs/sentence_transformers_docs',
    }

    if tool_name not in tool_paths:
        print(f"\n[ERRO] Ferramenta desconhecida: {tool_name}")
        print(f"Ferramentas disponiveis: {', '.join(tool_paths.keys())}")
        return

    path = tool_paths[tool_name]

    if not Path(path).exists():
        print(f"\n[ERRO] Caminho nao encontrado: {path}")
        print(f"Certifique-se de que a documentacao esta em: {path}")
        return

    if background:
        command_args = [
            sys.executable, # Caminho para o interpretador Python
            str(Path(__file__).resolve()), # Caminho absoluto para dis_main.py
            'process',
            tool_name,
            '--resume'
        ]
        # Iniciar o processo em segundo plano (DETACHED_PROCESS para Windows)
        try:
            subprocess.Popen(command_args, creationflags=subprocess.DETACHED_PROCESS, close_fds=True)
            print(f"\n[INFO] Processamento para {tool_name} iniciado em segundo plano. Você pode fechar este terminal.")
            sys.exit(0)
        except Exception as e:
            print(f"\n[ERRO] Falha ao iniciar processo em segundo plano: {e}")
            sys.exit(1)

    if resume:
        dis = DocumentationIntelligenceSystem()
        dis.connect()
        dis.cursor.execute("""
            SELECT id, local_path, documentation_type
            FROM documentation_sources
            WHERE tool_name = ? AND (status = 'pending' OR status = 'processing')
            ORDER BY extraction_date DESC
            LIMIT 1
        """, (tool_name,))
        existing_source = dis.cursor.fetchone()
        dis.disconnect()

        if existing_source:
            source_id, path, documentation_type = existing_source
            print(f"\n[INFO] Retomando processamento para {tool_name} (ID: {source_id})...")
            stats = dis.process_documentation(
                tool_name=tool_name,
                source_path=path,
                version='latest', # Versão é inferida do registro existente
                documentation_type=documentation_type
            )
        else:
            print(f"\n[AVISO] Nenhuma sessão de processamento 'pending' ou 'processing' encontrada para {tool_name}. Inicie um novo processamento.")
            return
    else:
        # Processar
        dis = DocumentationIntelligenceSystem()
        stats = dis.process_documentation(
            tool_name=tool_name,
            source_path=path,
            version='latest'
        )

    if 'error' not in stats:
        print(f"\n[OK] Documentacao processada: {tool_name}")
        print(f"  Arquivos processados: {stats['processed']}")
        print(f"  Tempo: {stats['duration']:.1f}s")


def cmd_stats():
    """Comando: Mostrar estatísticas"""

    print("\n" + "="*80)
    print("ESTATÍSTICAS DO SISTEMA")
    print("="*80)

    dis = DocumentationIntelligenceSystem()
    stats = dis.get_statistics()

    print(f"\n[GERAL]")
    print(f"  Total de fontes: {stats['total_sources']}")
    print(f"  Total de documentos processados: {stats['total_documents']}")

    # Obter e exibir estimativas de tempo
    estimates = dis.get_processing_estimate()
    print(f"  Total de documentos esperados: {estimates['total_expected_files']}")
    print(f"  Documentos restantes: {estimates['remaining_files']}")
    print(f"  Tempo médio por arquivo: {estimates['average_time_per_file_seconds']:.2f}s")
    print(f"  Tempo total estimado: {estimates['estimated_total_time_seconds'] / 3600:.2f}h")
    print(f"  Tempo restante estimado: {estimates['estimated_remaining_time_seconds'] / 3600:.2f}h")

    print(f"  Tamanho do banco: {stats['database_size_mb']:.2f} MB")

    if stats['by_tool']:
        print(f"\n[POR FERRAMENTA]")
        for tool_info in stats['by_tool']:
            print(f"  {tool_info['tool']}: {tool_info['files']} arquivos ({tool_info['versions']} versoes)")

    if stats['by_content_type']:
        print(f"\n[POR TIPO DE CONTEUDO]")
        for content_type, count in stats['by_content_type'].items():
            print(f"  {content_type}: {count}")

    if stats['top_documents']:
        print(f"\n[TOP 5 DOCUMENTOS - IMPORTANCIA]")
        for doc in stats['top_documents'][:5]:
            print(f"  [{doc['tool']}] {doc['title'][:60]}... ({doc['score']:.1f}/10)")

    print("\n" + "="*80)


def cmd_list():
    """Comando: Listar documentações"""

    print("\n" + "="*80)
    print("DOCUMENTAÇÕES PROCESSADAS")
    print("="*80)

    dis = DocumentationIntelligenceSystem()
    dis.connect()

    dis.cursor.execute("""
        SELECT tool_name, version, total_files, extraction_date, status
        FROM documentation_sources
        ORDER BY extraction_date DESC
    """)

    sources = dis.cursor.fetchall()

    if not sources:
        print("\n[AVISO] Nenhuma documentacao processada ainda.")
        print("Use: python dis_main.py process <tool>")
    else:
        for source in sources:
            tool, version, files, date, status = source
            print(f"\n[DOC] {tool} (v{version})")
            print(f"  Arquivos: {files}")
            print(f"  Status: {status}")
            print(f"  Data: {date}")

    dis.disconnect()
    print("\n" + "="*80)


def cmd_context(phase: str):
    """Comando: Obter contexto para fase"""

    print("\n" + "="*80)
    print(f"CONTEXTO PARA FASE: {phase}")
    print("="*80)

    dis = DocumentationIntelligenceSystem()
    context = dis.get_phase_context(phase)

    print(f"\n{context['summary']}")

    # Mostrar resumo de cada tipo de conteúdo
    content = context['content']

    if content['concepts']:
        print(f"\n[CONCEITOS] ({len(content['concepts'])})")
        for concept in content['concepts'][:3]:
            print(f"  - {concept['concept_name']}: {concept['definition'][:80]}...")

    if content['howtos']:
        print(f"\n[HOW-TOS] ({len(content['howtos'])})")
        for howto in content['howtos'][:3]:
            print(f"  - {howto['title']}")

    if content['code_samples']:
        print(f"\n[CODE SAMPLES] ({len(content['code_samples'])})")
        for sample in content['code_samples'][:3]:
            print(f"  - [{sample['language']}] {sample['title']}")

    print("\n" + "="*80)


def main():
    """Função principal"""

    if len(sys.argv) < 2:
        # Se nenhum comando for fornecido, verificar processos pendentes
        dis_instance = DocumentationIntelligenceSystem()
        pending_processes = dis_instance.check_for_pending_processes()

        if pending_processes:
            if sys.stdin.isatty(): # Se estiver em um terminal interativo
                print("\n[INFO] Processos de documentação pendentes encontrados:")
                for pp in pending_processes:
                    print(f"  - Ferramenta: {pp['tool_name']} (ID: {pp['id']})")
                
                response = input("Deseja retomar o processamento? (s/n): ").lower()
                if response == 's':
                    # Retomar o primeiro processo pendente encontrado
                    tool_to_resume = pending_processes[0]['tool_name']
                    print(f"Retomando processamento para: {tool_to_resume}...")
                    cmd_process(tool_to_resume, resume=True)
                    sys.exit(0)
                else:
                    print("Processamento não retomado. Iniciando normalmente...")
            else: # Não interativo, iniciar automaticamente em background
                print("\n[INFO] Processos de documentação pendentes encontrados (não interativo). Iniciando retomada em segundo plano...")
                for pp in pending_processes:
                    tool_to_resume = pp['tool_name']
                    print(f"Iniciando retomada para {tool_to_resume} em segundo plano...")
                    cmd_process(tool_to_resume, resume=True, background=True)
                sys.exit(0)
        
        show_help()
        sys.exit(0)

    command = sys.argv[1].lower()

    commands = {
        'init': cmd_init,
        'stats': cmd_stats,
        'list': cmd_list,
        'help': show_help,
        '-h': show_help,
        '--help': show_help,
    }

    if command == 'process':
        if len(sys.argv) < 3:
            print("\n[ERRO] Especifique a ferramenta")
            print("Uso: python dis_main.py process <tool> [--resume] [--background]")
            sys.exit(1)
        
        tool_name = sys.argv[2]
        resume_flag = '--resume' in sys.argv
        background_flag = '--background' in sys.argv

        if background_flag and not resume_flag:
            print("\n[ERRO] A flag --background só pode ser usada em conjunto com --resume.")
            sys.exit(1)

        cmd_process(tool_name, resume=resume_flag, background=background_flag)

    elif command == 'context':
        if len(sys.argv) < 3:
            print("\n[ERRO] Especifique a fase")
            print("Uso: python dis_main.py context <phase>")
            sys.exit(1)
        cmd_context(sys.argv[2])

    elif command in commands:
        commands[command]()

    else:
        print(f"\n[ERRO] Comando desconhecido: {command}")
        print("Use 'python dis_main.py help' para ver comandos disponiveis")
        sys.exit(1)


if __name__ == "__main__":
    main()
