"""
Semantic Search Engine
Provides intelligent semantic search using ChromaDB and sentence-transformers.
"""

from typing import List, Dict, Any, Optional
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions


class SemanticSearchEngine:
    """
    Semantic search engine for DIS documentation.

    Uses ChromaDB with sentence-transformers (all-MiniLM-L6-v2) to provide
    semantic search capabilities over technical documentation.

    Features:
    - Semantic similarity search (understands context, not just keywords)
    - Metadata filtering (by table, source_id, etc.)
    - Relevance scoring
    - Fast queries (< 100ms target)

    Example:
        >>> engine = SemanticSearchEngine()
        >>> results = engine.search("vector database best practices", top_k=5)
        >>> for result in results:
        ...     print(f"{result['relevance_score']:.2f}: {result['content'][:100]}")
    """

    def __init__(self, chromadb_path: Optional[Path] = None, embedding_function: Optional[Any] = None):
        """
        Initialize semantic search engine.

        Args:
            chromadb_path: Path to ChromaDB database directory.
                          Defaults to data/chromadb
        """
        if chromadb_path is None:
            chromadb_path = Path(__file__).parent.parent.parent / "data" / "chromadb"

        self.chromadb_path = chromadb_path

        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(path=str(self.chromadb_path))

        # Configure embedding function (same as indexing)
        if embedding_function is None:
            self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
            )
        else:
            self.embedding_function = embedding_function

        # Get collection
        try:
            self.collection = self.client.get_collection(
                name="dis_documentation",
                embedding_function=self.embedding_function
            )
        except Exception as e:
            raise RuntimeError(
                f"ChromaDB collection 'dis_documentation' not found. "
                f"Run 'python scripts/index_dis.py' first. Error: {e}"
            )

    def search(
        self,
        query: str,
        table_filter: Optional[str] = None,
        top_k: int = 5,
        min_relevance: float = 0.0
    ) -> List[Dict[str, Any]]:
        """
        Search documents semantically.

        Args:
            query: Natural language query (e.g., "how to use vector databases")
            table_filter: Filter by table name (e.g., "code_samples")
            top_k: Number of results to return
            min_relevance: Minimum relevance score (0.0 - 1.0)

        Returns:
            List of results with:
            - id: Document ID
            - content: Document content
            - metadata: Document metadata (table, source_id, doc_id)
            - distance: Distance score (lower = more similar)
            - relevance_score: Relevance score (0.0 - 1.0, higher = more relevant)

        Example:
            >>> results = engine.search("langchain vector store", top_k=3)
            >>> print(f"Found {len(results)} results")
            >>> print(f"Best match: {results[0]['relevance_score']:.2f}")
        """
        # Build where clause for filters
        where = {}
        if table_filter:
            where["table"] = table_filter

        # Query ChromaDB
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=top_k,
                where=where if where else None
            )
        except Exception as e:
            raise RuntimeError(f"ChromaDB query failed: {e}")

        # Format results
        formatted_results = []

        if not results['ids'][0]:
            return []

        for i in range(len(results['ids'][0])):
            distance = results['distances'][0][i]
            relevance_score = 1.0 - distance  # Convert distance to relevance

            # Skip if below minimum relevance
            if relevance_score < min_relevance:
                continue

            formatted_results.append({
                "id": results['ids'][0][i],
                "content": results['documents'][0][i],
                "metadata": results['metadatas'][0][i],
                "distance": distance,
                "relevance_score": relevance_score
            })

        return formatted_results

    def search_by_table(
        self,
        query: str,
        table_name: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search within a specific table.

        Args:
            query: Search query
            table_name: Table to search in (e.g., "code_samples")
            top_k: Number of results

        Returns:
            List of results (same format as search())

        Example:
            >>> # Search only in code samples
            >>> results = engine.search_by_table(
            ...     "async function example",
            ...     table_name="code_samples",
            ...     top_k=5
            ... )
        """
        return self.search(query=query, table_filter=table_name, top_k=top_k)

    def get_stats(self) -> Dict[str, Any]:
        """
        Get collection statistics.

        Returns:
            Dictionary with:
            - total_documents: Total number of indexed documents
            - collection_name: Name of the collection
            - embedding_model: Name of embedding model
            - dimensions: Embedding dimensions

        Example:
            >>> stats = engine.get_stats()
            >>> print(f"Indexed: {stats['total_documents']} documents")
        """
        return {
            "total_documents": self.collection.count(),
            "collection_name": self.collection.name,
            "embedding_model": "all-MiniLM-L6-v2",
            "dimensions": 384
        }

    def similar_to_doc(
        self,
        doc_id: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Find documents similar to a given document.

        Args:
            doc_id: ID of the document to find similar documents for
            top_k: Number of similar documents to return

        Returns:
            List of similar documents

        Example:
            >>> # Find similar documents to a specific doc
            >>> results = engine.similar_to_doc(
            ...     doc_id="code_samples_123",
            ...     top_k=5
            ... )
        """
        # Get the document
        doc = self.collection.get(ids=[doc_id])

        if not doc['documents']:
            raise ValueError(f"Document not found: {doc_id}")

        # Use its content as the query
        query_text = doc['documents'][0]

        # Search (will include the original document)
        results = self.search(query=query_text, top_k=top_k + 1)

        # Remove the original document from results
        results = [r for r in results if r['id'] != doc_id]

        return results[:top_k]


# Example usage
if __name__ == "__main__":
    import sys

    # Fix encoding for Windows
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    print("[INFO] Initializing Semantic Search Engine...")

    try:
        engine = SemanticSearchEngine()
        stats = engine.get_stats()

        print(f"[OK] Engine initialized successfully!")
        print(f"[INFO] Indexed documents: {stats['total_documents']:,}")
        print(f"[INFO] Embedding model: {stats['embedding_model']}")
        print(f"[INFO] Dimensions: {stats['dimensions']}")

        # Example search
        print(f"\n[TEST] Searching for 'vector database best practices'...")
        results = engine.search("vector database best practices", top_k=3)

        print(f"[OK] Found {len(results)} results:")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. Relevance: {result['relevance_score']:.2f}")
            print(f"   Table: {result['metadata']['table']}")
            print(f"   Content: {result['content'][:150]}...")

    except RuntimeError as e:
        print(f"[ERROR] {e}")
        print(f"[HINT] Run: python scripts/setup_chromadb.py")
        print(f"[HINT] Then: python scripts/index_dis.py")
        sys.exit(1)
