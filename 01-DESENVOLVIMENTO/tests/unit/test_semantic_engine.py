"""
Unit Tests for Semantic Search Engine
Tests the core functionality of the semantic search module.
"""

import pytest
from unittest.mock import Mock, MagicMock, patch
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from search.semantic_engine import SemanticSearchEngine


class TestSemanticSearchEngine:
    """Test cases for SemanticSearchEngine class."""

    @pytest.fixture
    def mock_chromadb(self):
        """Mock ChromaDB client and collection."""
        with patch('search.semantic_engine.chromadb') as mock_chroma:
            # Mock client
            mock_client = MagicMock()
            mock_chroma.PersistentClient.return_value = mock_client

            # Mock collection
            mock_collection = MagicMock()
            mock_collection.name = "dis_documentation"
            mock_collection.count.return_value = 5009
            mock_client.get_collection.return_value = mock_collection

            yield mock_client, mock_collection

    @pytest.fixture
    def engine(self, mock_chromadb):
        """Create SemanticSearchEngine instance with mocked ChromaDB and embedding function."""
        mock_client, mock_collection = mock_chromadb
        
        # Mock the embedding function
        mock_embedding_function = MagicMock()
        mock_embedding_function.return_value = [0.1, 0.2, 0.3] # Example embedding
        
        engine = SemanticSearchEngine(embedding_function=mock_embedding_function)
        engine.collection = mock_collection
        return engine

    def test_initialization(self, mock_chromadb):
        """Test engine initialization."""
        engine = SemanticSearchEngine()
        assert engine is not None
        assert engine.chromadb_path is not None

    def test_search_basic(self, engine, mock_chromadb):
        """Test basic search functionality."""
        mock_client, mock_collection = mock_chromadb

        # Mock query results
        mock_collection.query.return_value = {
            'ids': [['doc1', 'doc2']],
            'documents': [['content 1', 'content 2']],
            'metadatas': [[
                {'table': 'code_samples', 'doc_id': 1},
                {'table': 'api_reference', 'doc_id': 2}
            ]],
            'distances': [[0.1, 0.2]]
        }

        results = engine.search("test query", top_k=2)

        assert len(results) == 2
        assert results[0]['id'] == 'doc1'
        assert results[0]['content'] == 'content 1'
        assert results[0]['relevance_score'] == pytest.approx(0.9, 0.01)
        assert results[1]['relevance_score'] == pytest.approx(0.8, 0.01)

    def test_search_with_table_filter(self, engine, mock_chromadb):
        """Test search with table filter."""
        mock_client, mock_collection = mock_chromadb

        mock_collection.query.return_value = {
            'ids': [['doc1']],
            'documents': [['filtered content']],
            'metadatas': [[{'table': 'code_samples', 'doc_id': 1}]],
            'distances': [[0.15]]
        }

        results = engine.search(
            "test query",
            table_filter="code_samples",
            top_k=5
        )

        # Verify where clause was passed
        call_args = mock_collection.query.call_args
        assert call_args[1]['where'] == {'table': 'code_samples'}

    def test_search_with_min_relevance(self, engine, mock_chromadb):
        """Test search with minimum relevance filter."""
        mock_client, mock_collection = mock_chromadb

        mock_collection.query.return_value = {
            'ids': [['doc1', 'doc2', 'doc3']],
            'documents': [['high', 'medium', 'low']],
            'metadatas': [[{}, {}, {}]],
            'distances': [[0.1, 0.4, 0.7]]  # Relevances: 0.9, 0.6, 0.3
        }

        results = engine.search(
            "test query",
            min_relevance=0.5,
            top_k=5
        )

        # Only first two results should pass (relevance >= 0.5)
        assert len(results) == 2
        assert results[0]['relevance_score'] >= 0.5
        assert results[1]['relevance_score'] >= 0.5

    def test_search_empty_results(self, engine, mock_chromadb):
        """Test search with no results."""
        mock_client, mock_collection = mock_chromadb

        mock_collection.query.return_value = {
            'ids': [[]],
            'documents': [[]],
            'metadatas': [[]],
            'distances': [[]]
        }

        results = engine.search("no results query")
        assert len(results) == 0

    def test_search_by_table(self, engine, mock_chromadb):
        """Test search_by_table method."""
        mock_client, mock_collection = mock_chromadb

        mock_collection.query.return_value = {
            'ids': [['doc1']],
            'documents': [['content']],
            'metadatas': [[{'table': 'api_reference'}]],
            'distances': [[0.1]]
        }

        results = engine.search_by_table(
            "test query",
            table_name="api_reference",
            top_k=3
        )

        assert len(results) == 1
        call_args = mock_collection.query.call_args
        assert call_args[1]['where'] == {'table': 'api_reference'}

    def test_get_stats(self, engine, mock_chromadb):
        """Test get_stats method."""
        mock_client, mock_collection = mock_chromadb
        mock_collection.count.return_value = 5009
        mock_collection.name = "dis_documentation"

        stats = engine.get_stats()

        assert stats['total_documents'] == 5009
        assert stats['collection_name'] == "dis_documentation"
        assert stats['embedding_model'] == "all-MiniLM-L6-v2"
        assert stats['dimensions'] == 384

    def test_similar_to_doc(self, engine, mock_chromadb):
        """Test similar_to_doc method."""
        mock_client, mock_collection = mock_chromadb

        # Mock get() for original doc
        mock_collection.get.return_value = {
            'documents': ['original content']
        }

        # Mock query() for similar docs
        mock_collection.query.return_value = {
            'ids': [['orig_doc', 'similar1', 'similar2']],
            'documents': [['original content', 'similar 1', 'similar 2']],
            'metadatas': [[{}, {}, {}]],
            'distances': [[0.0, 0.1, 0.2]]
        }

        results = engine.similar_to_doc("orig_doc", top_k=5)

        # Should exclude original doc
        assert len(results) == 2
        assert results[0]['id'] == 'similar1'
        assert results[1]['id'] == 'similar2'

    def test_similar_to_doc_not_found(self, engine, mock_chromadb):
        """Test similar_to_doc with non-existent document."""
        mock_client, mock_collection = mock_chromadb

        mock_collection.get.return_value = {
            'documents': []
        }

        with pytest.raises(ValueError, match="Document not found"):
            engine.similar_to_doc("nonexistent_doc")

    def test_search_query_exception(self, engine, mock_chromadb):
        """Test search handling of ChromaDB exceptions."""
        mock_client, mock_collection = mock_chromadb

        mock_collection.query.side_effect = Exception("ChromaDB error")

        with pytest.raises(RuntimeError, match="ChromaDB query failed"):
            engine.search("test query")

    def test_relevance_score_calculation(self, engine, mock_chromadb):
        """Test relevance score calculation from distance."""
        mock_client, mock_collection = mock_chromadb

        # Distance 0.0 -> Relevance 1.0 (perfect match)
        # Distance 1.0 -> Relevance 0.0 (no match)
        mock_collection.query.return_value = {
            'ids': [['perfect', 'good', 'poor']],
            'documents': [['a', 'b', 'c']],
            'metadatas': [[{}, {}, {}]],
            'distances': [[0.0, 0.3, 0.9]]
        }

        results = engine.search("test")

        assert results[0]['relevance_score'] == pytest.approx(1.0)
        assert results[1]['relevance_score'] == pytest.approx(0.7)
        assert results[2]['relevance_score'] == pytest.approx(0.1)

    def test_metadata_preservation(self, engine, mock_chromadb):
        """Test that metadata is preserved in results."""
        mock_client, mock_collection = mock_chromadb

        metadata = {
            'table': 'code_samples',
            'source_id': 42,
            'doc_id': 123
        }

        mock_collection.query.return_value = {
            'ids': [['doc1']],
            'documents': [['content']],
            'metadatas': [[metadata]],
            'distances': [[0.1]]
        }

        results = engine.search("test")

        assert results[0]['metadata'] == metadata
        assert results[0]['metadata']['table'] == 'code_samples'
        assert results[0]['metadata']['source_id'] == 42


class TestSemanticSearchEngineIntegration:
    """Integration tests (require actual ChromaDB setup)."""

    @pytest.mark.skip(reason="Requires ChromaDB to be indexed")
    def test_real_search(self):
        """Test with real ChromaDB (only runs if ChromaDB is set up)."""
        try:
            engine = SemanticSearchEngine()
            results = engine.search("vector database", top_k=5)
            assert len(results) > 0
            assert all('relevance_score' in r for r in results)
        except RuntimeError:
            pytest.skip("ChromaDB not set up")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
