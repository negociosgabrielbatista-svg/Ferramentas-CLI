"""
Documentation Intelligence System - Database Schema
Cria e gerencia o schema do banco de dados SQLite para documentação técnica
"""

import sqlite3
import logging
from pathlib import Path
from typing import Optional
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocumentationDatabaseSchema:
    """
    Gerencia a criação e manutenção do schema do banco de dados de documentação
    """

    def __init__(self, db_path: str = "dis_data/documentation.db"):
        """
        Inicializa o schema manager

        Args:
            db_path: Caminho para o arquivo do banco de dados
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = None
        self.cursor = None

    def connect(self):
        """Conecta ao banco de dados"""
        self.conn = sqlite3.connect(str(self.db_path))
        self.cursor = self.conn.cursor()
        logger.info(f"Conectado ao banco: {self.db_path}")

    def disconnect(self):
        """Desconecta do banco de dados"""
        if self.conn:
            self.conn.close()
            logger.info("Desconectado do banco")

    def create_all_tables(self):
        """Cria todas as tabelas do schema"""

        logger.info("Criando schema de documentação...")

        # Tabela principal de fontes de documentação
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS documentation_sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tool_name TEXT NOT NULL,
                version TEXT,
                repository_url TEXT,
                local_path TEXT,
                documentation_type TEXT,
                language TEXT,
                total_files INTEGER DEFAULT 0,
                extraction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'pending', -- pending, processing, completed, failed
                notes TEXT
            )
        """)

        # Tabela de conteúdo extraído
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS documentation_content (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                file_path TEXT,
                content_type TEXT,
                title TEXT,
                section_hierarchy TEXT,
                raw_content TEXT,
                cleaned_content TEXT,
                content_hash TEXT,
                importance_score REAL DEFAULT 5.0,
                word_count INTEGER,
                processing_duration_seconds REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (source_id) REFERENCES documentation_sources(id)
            )
        """)

        # Tabela de conceitos técnicos
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS technical_concepts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_content_id INTEGER,
                concept_name TEXT NOT NULL,
                concept_category TEXT,
                definition TEXT,
                detailed_explanation TEXT,
                use_cases TEXT,
                related_concepts TEXT,
                importance REAL DEFAULT 5.0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de code samples
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS code_samples (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_content_id INTEGER,
                sample_title TEXT,
                programming_language TEXT,
                code_snippet TEXT,
                explanation TEXT,
                context TEXT,
                complexity_level TEXT,
                tags TEXT,
                line_count INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de tutoriais e howtos
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS howtos_tutorials (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_content_id INTEGER,
                tutorial_title TEXT,
                tutorial_type TEXT,
                objective TEXT,
                prerequisites TEXT,
                steps TEXT,
                expected_outcome TEXT,
                difficulty_level TEXT,
                estimated_time TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de referência de API
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS api_reference (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_content_id INTEGER,
                api_type TEXT,
                api_name TEXT,
                signature TEXT,
                parameters TEXT,
                return_type TEXT,
                description TEXT,
                usage_example TEXT,
                related_apis TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de design patterns
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS design_patterns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_content_id INTEGER,
                pattern_name TEXT,
                pattern_type TEXT,
                problem_statement TEXT,
                solution TEXT,
                implementation TEXT,
                when_to_use TEXT,
                when_not_to_use TEXT,
                alternatives TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de keywords para busca
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS documentation_keywords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                keyword TEXT NOT NULL,
                tool_name TEXT,
                content_type TEXT,
                table_target TEXT,
                confidence REAL,
                context TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Tabela de relacionamentos entre documentos
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS document_relationships (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_doc_id INTEGER,
                target_doc_id INTEGER,
                relationship_type TEXT,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (source_doc_id) REFERENCES documentation_content(id),
                FOREIGN KEY (target_doc_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de embeddings (para futuro)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS content_embeddings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_content_id INTEGER,
                embedding_model TEXT,
                embedding_vector BLOB,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
            )
        """)

        # Tabela de metadados de processamento
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS processing_metadata (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER,
                processing_stage TEXT,
                status TEXT,
                start_time TIMESTAMP,
                end_time TIMESTAMP,
                files_processed INTEGER DEFAULT 0,
                errors_count INTEGER DEFAULT 0,
                error_log TEXT,
                FOREIGN KEY (source_id) REFERENCES documentation_sources(id)
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS processed_files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                file_path TEXT NOT NULL,
                processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (source_id) REFERENCES documentation_sources(id)
            )
        """)

        self.conn.commit()
        logger.info("Tabelas criadas com sucesso")

    def create_indices(self):
        """Cria índices otimizados para performance"""

        logger.info("Criando índices...")

        indices = [
            # Índices para documentation_sources
            "CREATE INDEX IF NOT EXISTS idx_sources_tool ON documentation_sources(tool_name)",
            "CREATE INDEX IF NOT EXISTS idx_sources_status ON documentation_sources(status)",

            # Índices para documentation_content
            "CREATE INDEX IF NOT EXISTS idx_content_source ON documentation_content(source_id)",
            "CREATE INDEX IF NOT EXISTS idx_content_type ON documentation_content(content_type)",
            "CREATE INDEX IF NOT EXISTS idx_content_importance ON documentation_content(importance_score)",
            "CREATE INDEX IF NOT EXISTS idx_content_hash ON documentation_content(content_hash)",
            "CREATE INDEX IF NOT EXISTS idx_content_title ON documentation_content(title)",

            # Índices para technical_concepts
            "CREATE INDEX IF NOT EXISTS idx_concept_name ON technical_concepts(concept_name)",
            "CREATE INDEX IF NOT EXISTS idx_concept_category ON technical_concepts(concept_category)",
            "CREATE INDEX IF NOT EXISTS idx_concept_doc ON technical_concepts(doc_content_id)",

            # Índices para code_samples
            "CREATE INDEX IF NOT EXISTS idx_code_language ON code_samples(programming_language)",
            "CREATE INDEX IF NOT EXISTS idx_code_doc ON code_samples(doc_content_id)",

            # Índices para howtos_tutorials
            "CREATE INDEX IF NOT EXISTS idx_tutorial_type ON howtos_tutorials(tutorial_type)",
            "CREATE INDEX IF NOT EXISTS idx_tutorial_difficulty ON howtos_tutorials(difficulty_level)",

            # Índices para api_reference
            "CREATE INDEX IF NOT EXISTS idx_api_name ON api_reference(api_name)",
            "CREATE INDEX IF NOT EXISTS idx_api_type ON api_reference(api_type)",

            # Índices para design_patterns
            "CREATE INDEX IF NOT EXISTS idx_pattern_name ON design_patterns(pattern_name)",
            "CREATE INDEX IF NOT EXISTS idx_pattern_type ON design_patterns(pattern_type)",

            # Índices para keywords
            "CREATE INDEX IF NOT EXISTS idx_keyword ON documentation_keywords(keyword)",
            "CREATE INDEX IF NOT EXISTS idx_keyword_tool ON documentation_keywords(tool_name)",
            "CREATE INDEX IF NOT EXISTS idx_keyword_composite ON documentation_keywords(keyword, tool_name)",
            # Índices para processed_files
            "CREATE INDEX IF NOT EXISTS idx_processed_files_source ON processed_files(source_id)",
            "CREATE INDEX IF NOT EXISTS idx_processed_files_path ON processed_files(file_path)",

            # Índices para processing_metadata
        ]

        for idx_sql in indices:
            try:
                self.cursor.execute(idx_sql)
            except sqlite3.OperationalError as e:
                logger.debug(f"Índice já existe ou erro: {e}")

        self.conn.commit()
        logger.info(f"Criados {len(indices)} índices")

    def initialize_database(self):
        """Inicializa completamente o banco de dados"""

        self.connect()
        self.create_all_tables()
        self.create_indices()
        self.disconnect()

        logger.info(f"✅ Banco de dados inicializado: {self.db_path}")

    def get_statistics(self) -> dict:
        """Retorna estatísticas do banco de dados"""

        self.connect()

        stats = {
            'database_path': str(self.db_path),
            'database_size_mb': self.db_path.stat().st_size / (1024 * 1024) if self.db_path.exists() else 0,
            'created_at': datetime.now().isoformat()
        }

        # Contagem de registros por tabela
        tables = [
            'documentation_sources',
            'documentation_content',
            'technical_concepts',
            'code_samples',
            'howtos_tutorials',
            'api_reference',
            'design_patterns',
            'documentation_keywords'
        ]

        for table in tables:
            try:
                self.cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = self.cursor.fetchone()[0]
                stats[f'total_{table}'] = count
            except sqlite3.Error as e:
                logger.error(f"Erro ao contar {table}: {e}")
                stats[f'total_{table}'] = 0

        self.disconnect()

        return stats

    def reset_database(self):
        """CUIDADO: Remove e recria o banco de dados"""

        if self.db_path.exists():
            logger.warning(f"Removendo banco existente: {self.db_path}")
            self.db_path.unlink()

        self.initialize_database()
        logger.info("✅ Banco de dados resetado")


def main():
    """Teste do schema"""

    print("="*80)
    print("DOCUMENTATION DATABASE SCHEMA - INICIALIZAÇÃO")
    print("="*80)

    # Criar schema
    schema = DocumentationDatabaseSchema()

    print("\n[1/3] Inicializando banco de dados...")
    schema.initialize_database()

    print("\n[2/3] Obtendo estatísticas...")
    stats = schema.get_statistics()

    print(f"\n📊 Estatísticas do Banco:")
    print(f"  Caminho: {stats['database_path']}")
    print(f"  Tamanho: {stats['database_size_mb']:.2f} MB")
    print(f"\n📋 Registros por tabela:")
    for key, value in stats.items():
        if key.startswith('total_'):
            table_name = key.replace('total_', '')
            print(f"  {table_name}: {value}")

    print("\n[3/3] Teste de escrita...")
    schema.connect()
    schema.cursor.execute("""
        INSERT INTO documentation_sources
        (tool_name, version, documentation_type, language, status)
        VALUES (?, ?, ?, ?, ?)
    """, ('test_tool', '1.0', 'framework', 'python', 'test'))
    schema.conn.commit()

    schema.cursor.execute("SELECT COUNT(*) FROM documentation_sources")
    count = schema.cursor.fetchone()[0]
    print(f"  ✅ Teste de escrita bem-sucedido: {count} registro(s)")

    schema.disconnect()

    print("\n" + "="*80)
    print("✅ INICIALIZAÇÃO COMPLETA")
    print("="*80)
    print(f"\nBanco de dados criado em: {schema.db_path}")
    print("Pronto para receber documentações!")


if __name__ == "__main__":
    main()
