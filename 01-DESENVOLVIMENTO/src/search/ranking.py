"""
Ranking Algorithms
Advanced ranking and re-ranking algorithms for search results.
"""

from typing import List, Dict, Any, Optional
import numpy as np


class ResultRanker:
    """
    Advanced ranking algorithms for search results.

    Provides multiple ranking strategies:
    - Relevance-based (distance scores)
    - Hybrid (combines multiple signals)
    - Context-aware (considers metadata)
    """

    @staticmethod
    def rank_by_relevance(
        results: List[Dict[str, Any]],
        reverse: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Rank results by relevance score.

        Args:
            results: List of search results
            reverse: If True, highest relevance first (default)

        Returns:
            Sorted list of results

        Example:
            >>> ranker = ResultRanker()
            >>> ranked = ranker.rank_by_relevance(results)
        """
        return sorted(
            results,
            key=lambda x: x.get('relevance_score', 0.0),
            reverse=reverse
        )

    @staticmethod
    def rank_by_table_priority(
        results: List[Dict[str, Any]],
        table_priority: Dict[str, int]
    ) -> List[Dict[str, Any]]:
        """
        Rank results considering table priority.

        Args:
            results: List of search results
            table_priority: Dict mapping table names to priority scores
                           (higher = more important)

        Returns:
            Re-ranked results

        Example:
            >>> priority = {
            ...     "api_reference": 10,
            ...     "code_samples": 8,
            ...     "howtos_tutorials": 6,
            ...     "technical_concepts": 4,
            ...     "documentation_content": 2
            ... }
            >>> ranker = ResultRanker()
            >>> ranked = ranker.rank_by_table_priority(results, priority)
        """
        def get_combined_score(result):
            relevance = result.get('relevance_score', 0.0)
            table = result.get('metadata', {}).get('table', '')
            priority = table_priority.get(table, 1)

            # Combine relevance and priority
            # Priority is weighted less (0.3) than relevance (0.7)
            return (0.7 * relevance) + (0.3 * (priority / 10.0))

        return sorted(results, key=get_combined_score, reverse=True)

    @staticmethod
    def diversity_rerank(
        results: List[Dict[str, Any]],
        diversity_weight: float = 0.3,
        max_per_table: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Re-rank results to increase diversity (avoid too many from same table).

        Args:
            results: List of search results
            diversity_weight: Weight for diversity (0.0 - 1.0)
            max_per_table: Maximum results per table

        Returns:
            Re-ranked results with better diversity

        Example:
            >>> ranker = ResultRanker()
            >>> ranked = ranker.diversity_rerank(results, diversity_weight=0.3)
        """
        if not results:
            return []

        reranked = []
        table_counts: Dict[str, int] = {}

        # First pass: Add results up to max_per_table
        for result in results:
            table = result.get('metadata', {}).get('table', 'unknown')
            count = table_counts.get(table, 0)

            if count < max_per_table:
                reranked.append(result)
                table_counts[table] = count + 1

        return reranked

    @staticmethod
    def boost_by_keywords(
        results: List[Dict[str, Any]],
        keywords: List[str],
        boost_factor: float = 0.2
    ) -> List[Dict[str, Any]]:
        """
        Boost results that contain specific keywords.

        Args:
            results: List of search results
            keywords: List of keywords to boost
            boost_factor: Amount to boost relevance (e.g., 0.2 = +20%)

        Returns:
            Results with boosted scores

        Example:
            >>> ranker = ResultRanker()
            >>> boosted = ranker.boost_by_keywords(
            ...     results,
            ...     keywords=["async", "await"],
            ...     boost_factor=0.2
            ... )
        """
        boosted_results = []

        for result in results:
            content = result.get('content', '').lower()
            relevance = result.get('relevance_score', 0.0)

            # Check for keyword matches
            keyword_matches = sum(
                1 for keyword in keywords
                if keyword.lower() in content
            )

            # Boost score
            if keyword_matches > 0:
                boost = boost_factor * keyword_matches
                relevance = min(1.0, relevance + boost)

            boosted_result = result.copy()
            boosted_result['relevance_score'] = relevance
            boosted_results.append(boosted_result)

        # Re-sort by new relevance scores
        return sorted(
            boosted_results,
            key=lambda x: x['relevance_score'],
            reverse=True
        )

    @staticmethod
    def filter_by_threshold(
        results: List[Dict[str, Any]],
        min_relevance: float = 0.5
    ) -> List[Dict[str, Any]]:
        """
        Filter out results below relevance threshold.

        Args:
            results: List of search results
            min_relevance: Minimum relevance score (0.0 - 1.0)

        Returns:
            Filtered results

        Example:
            >>> ranker = ResultRanker()
            >>> filtered = ranker.filter_by_threshold(results, min_relevance=0.7)
        """
        return [
            result for result in results
            if result.get('relevance_score', 0.0) >= min_relevance
        ]


# Example usage
if __name__ == "__main__":
    import sys

    # Fix encoding for Windows
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    print("[INFO] Testing ResultRanker...")

    # Sample results
    sample_results = [
        {
            "id": "code_samples_1",
            "content": "async function with await example",
            "relevance_score": 0.85,
            "metadata": {"table": "code_samples"}
        },
        {
            "id": "api_reference_1",
            "content": "API documentation for async operations",
            "relevance_score": 0.90,
            "metadata": {"table": "api_reference"}
        },
        {
            "id": "code_samples_2",
            "content": "another code example",
            "relevance_score": 0.75,
            "metadata": {"table": "code_samples"}
        },
        {
            "id": "howtos_1",
            "content": "tutorial on async programming",
            "relevance_score": 0.80,
            "metadata": {"table": "howtos_tutorials"}
        }
    ]

    ranker = ResultRanker()

    # Test relevance ranking
    ranked = ranker.rank_by_relevance(sample_results)
    print(f"[OK] Ranked by relevance:")
    for r in ranked:
        print(f"  - {r['relevance_score']:.2f}: {r['metadata']['table']}")

    # Test table priority
    priority = {
        "api_reference": 10,
        "code_samples": 8,
        "howtos_tutorials": 6
    }
    ranked = ranker.rank_by_table_priority(sample_results, priority)
    print(f"\n[OK] Ranked by table priority:")
    for r in ranked:
        print(f"  - {r['relevance_score']:.2f} ({r['metadata']['table']})")

    # Test keyword boost
    boosted = ranker.boost_by_keywords(sample_results, keywords=["async", "await"])
    print(f"\n[OK] Boosted by keywords:")
    for r in boosted:
        print(f"  - {r['relevance_score']:.2f}: {r['content'][:50]}")

    print(f"\n[SUCCESS] ResultRanker test complete!")
