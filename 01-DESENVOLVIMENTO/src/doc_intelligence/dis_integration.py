# src/doc_intelligence/dis_integration.py

import sqlite3
from pathlib import Path
from typing import List, Dict, Any

class DocIntelligenceLayer:
    """Camada de inteligÃªncia para interagir com o banco de dados DIS."""

    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        if not self.db_path.exists():
            raise FileNotFoundError(f"DIS database not found at {self.db_path}")
        self.conn = None

    def connect(self):
        """Estabelece a conexÃ£o com o banco de dados SQLite."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row # Permite acessar colunas por nome

    def close(self):
        """Fecha a conexÃ£o com o banco de dados."""
        if self.conn:
            self.conn.close()
            self.conn = None

    def get_phase_context(self, phase: str, tools: List[str] = None, include_types: List[str] = None, max_results: int = 5) -> Dict:
        """
        Recupera contexto de documentaÃ§Ã£o relevante para uma dada fase de desenvolvimento.
        """
        if not self.conn:
            self.connect()

        cursor = self.conn.cursor()
        
        query = """
        SELECT
            dc.title,
            dc.content_type,
            dc.cleaned_content,
            ds.tool_name,
            dc.importance_score
        FROM
            documentation_content dc
        JOIN
            documentation_sources ds ON dc.source_id = ds.id
        WHERE 1=1
        """
        params = []

        if tools:
            tool_placeholders = ', '.join(['?' for _ in tools])
            query += f" AND ds.tool_name IN ({tool_placeholders})"
            params.extend(tools)

        if include_types:
            type_placeholders = ', '.join(['?' for _ in include_types])
            query += f" AND dc.content_type IN ({type_placeholders})"
            params.extend(include_types)

        # Adicionar filtro por fase (placeholder, pois a fase nÃ£o estÃ¡ no DB diretamente)
        # Em uma implementaÃ§Ã£o real, haveria um mapeamento de fases para keywords ou tipos de conteÃºdo.
        # Por enquanto, a fase Ã© apenas um parÃ¢metro para o usuÃ¡rio.

        query += " ORDER BY dc.importance_score DESC LIMIT ?"
        params.append(max_results)

        cursor.execute(query, params)
        results = cursor.fetchall()

        context = {
            "phase": phase,
            "query_tools": tools,
            "query_types": include_types,
            "max_results": max_results,
            "content": []
        }
        for row in results:
            context["content"].append(dict(row))
        
        return context

    def get_stats(self) -> Dict:
        """Recupera estatÃ­sticas sobre o banco de dados DIS."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM documentation_sources")
        total_sources = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM documentation_content")
        total_documents = cursor.fetchone()[0]

        cursor.execute("""
            SELECT
                ds.tool_name,
                COUNT(dc.id)
            FROM
                documentation_content dc
            JOIN
                documentation_sources ds ON dc.source_id = ds.id
            GROUP BY
                ds.tool_name
            ORDER BY
                COUNT(dc.id) DESC
        """)
        docs_per_tool = {row[0]: row[1] for row in cursor.fetchall()}

        return {
            "total_sources": total_sources,
            "total_documents": total_documents,
            "documents_per_tool": docs_per_tool
        }

    def list_tools(self) -> List[str]:
        """Lista todos os nomes de ferramentas Ãºnicos no banco de dados DIS."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT DISTINCT tool_name FROM documentation_sources ORDER BY tool_name")
        return [row[0] for row in cursor.fetchall()]
