"""
Embeddings Utilities
Helper functions for managing and working with embeddings.
"""

from typing import List, Dict, Any, Optional
import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingManager:
    """
    Manages embeddings generation and caching.

    This class provides utilities for:
    - Generating embeddings from text
    - Caching embeddings for performance
    - Batch processing for efficiency
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize embedding manager.

        Args:
            model_name: Name of the sentence-transformers model
        """
        self.model_name = model_name
        self.model = None  # Lazy loading
        self._cache: Dict[str, np.ndarray] = {}

    def _load_model(self):
        """Load the model (lazy loading)."""
        if self.model is None:
            self.model = SentenceTransformer(self.model_name)

    def generate_embedding(
        self,
        text: str,
        use_cache: bool = True
    ) -> np.ndarray:
        """
        Generate embedding for a single text.

        Args:
            text: Text to generate embedding for
            use_cache: Whether to use cached embeddings

        Returns:
            Embedding vector (384 dimensions for all-MiniLM-L6-v2)

        Example:
            >>> manager = EmbeddingManager()
            >>> embedding = manager.generate_embedding("hello world")
            >>> print(embedding.shape)
            (384,)
        """
        # Check cache
        if use_cache and text in self._cache:
            return self._cache[text]

        # Load model if needed
        self._load_model()

        # Generate embedding
        embedding = self.model.encode(text, convert_to_numpy=True)

        # Cache it
        if use_cache:
            self._cache[text] = embedding

        return embedding

    def generate_embeddings_batch(
        self,
        texts: List[str],
        batch_size: int = 32,
        show_progress: bool = False
    ) -> np.ndarray:
        """
        Generate embeddings for multiple texts efficiently.

        Args:
            texts: List of texts to generate embeddings for
            batch_size: Batch size for processing
            show_progress: Whether to show progress bar

        Returns:
            Array of embeddings (n_texts x 384)

        Example:
            >>> manager = EmbeddingManager()
            >>> texts = ["text 1", "text 2", "text 3"]
            >>> embeddings = manager.generate_embeddings_batch(texts)
            >>> print(embeddings.shape)
            (3, 384)
        """
        # Load model if needed
        self._load_model()

        # Generate embeddings in batches
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=show_progress,
            convert_to_numpy=True
        )

        return embeddings

    def cosine_similarity(
        self,
        embedding1: np.ndarray,
        embedding2: np.ndarray
    ) -> float:
        """
        Calculate cosine similarity between two embeddings.

        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector

        Returns:
            Similarity score (0.0 - 1.0, higher = more similar)

        Example:
            >>> manager = EmbeddingManager()
            >>> emb1 = manager.generate_embedding("vector database")
            >>> emb2 = manager.generate_embedding("database for vectors")
            >>> similarity = manager.cosine_similarity(emb1, emb2)
            >>> print(f"Similarity: {similarity:.2f}")
        """
        # Normalize vectors
        norm1 = np.linalg.norm(embedding1)
        norm2 = np.linalg.norm(embedding2)

        if norm1 == 0 or norm2 == 0:
            return 0.0

        # Calculate cosine similarity
        similarity = np.dot(embedding1, embedding2) / (norm1 * norm2)

        return float(similarity)

    def get_cache_size(self) -> int:
        """
        Get number of cached embeddings.

        Returns:
            Number of cached embeddings
        """
        return len(self._cache)

    def clear_cache(self):
        """Clear the embedding cache."""
        self._cache.clear()

    def cache_stats(self) -> Dict[str, Any]:
        """
        Get cache statistics.

        Returns:
            Dictionary with cache statistics
        """
        total_size_bytes = sum(
            emb.nbytes for emb in self._cache.values()
        )

        return {
            "cached_embeddings": len(self._cache),
            "total_size_mb": total_size_bytes / (1024 * 1024),
            "model_name": self.model_name
        }


# Example usage
if __name__ == "__main__":
    import sys

    # Fix encoding for Windows
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    print("[INFO] Testing EmbeddingManager...")

    manager = EmbeddingManager()

    # Test single embedding
    text = "vector database best practices"
    embedding = manager.generate_embedding(text)
    print(f"[OK] Generated embedding: shape={embedding.shape}")

    # Test batch embeddings
    texts = [
        "LangChain vector store",
        "ChromaDB semantic search",
        "Embeddings for AI"
    ]
    embeddings = manager.generate_embeddings_batch(texts)
    print(f"[OK] Batch embeddings: shape={embeddings.shape}")

    # Test similarity
    emb1 = manager.generate_embedding("vector database")
    emb2 = manager.generate_embedding("database for vectors")
    similarity = manager.cosine_similarity(emb1, emb2)
    print(f"[OK] Similarity: {similarity:.2f}")

    # Cache stats
    stats = manager.cache_stats()
    print(f"[INFO] Cache: {stats['cached_embeddings']} embeddings, {stats['total_size_mb']:.2f} MB")

    print(f"\n[SUCCESS] EmbeddingManager test complete!")
