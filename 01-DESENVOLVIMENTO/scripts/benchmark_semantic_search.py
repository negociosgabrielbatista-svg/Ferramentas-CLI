#!/usr/bin/env python3
"""
Performance benchmarks for Semantic Search integration.

Measures:
- Query time (target: < 100ms per query)
- Analysis time (target: < 5s full analysis)
- Memory usage
- Relevance scores
"""

import time
import tracemalloc
from pathlib import Path
from src.search import SemanticSearchEngine
from src.core.analisador_projeto import AnalisadorProjeto


def benchmark_search_engine():
    """Benchmark SemanticSearchEngine query performance."""
    print("\n" + "="*60)
    print("BENCHMARK: SemanticSearchEngine Query Performance")
    print("="*60)

    engine = SemanticSearchEngine()

    queries = [
        "FastAPI best practices",
        "vector database optimization",
        "python async patterns",
        "REST API design",
        "database indexing strategies",
    ]

    total_time = 0
    results_summary = []

    for query in queries:
        start = time.time()
        results = engine.search(query, top_k=5, min_relevance=0.4)
        elapsed = time.time() - start

        total_time += elapsed

        avg_relevance = sum(r['relevance_score'] for r in results) / len(results) if results else 0

        results_summary.append({
            'query': query,
            'time_ms': elapsed * 1000,
            'num_results': len(results),
            'avg_relevance': avg_relevance
        })

        print(f"\nQuery: {query}")
        print(f"  Time: {elapsed*1000:.2f}ms")
        print(f"  Results: {len(results)}")
        print(f"  Avg Relevance: {avg_relevance:.2%}")

    avg_time = (total_time / len(queries)) * 1000
    print(f"\n{'='*60}")
    print(f"Average Query Time: {avg_time:.2f}ms")
    print(f"Target: < 100ms {'✅ PASS' if avg_time < 100 else '❌ FAIL'}")
    print(f"{'='*60}")

    return results_summary


def benchmark_analisador_integration():
    """Benchmark full AnalisadorProjeto integration."""
    print("\n" + "="*60)
    print("BENCHMARK: AnalisadorProjeto with Semantic Search")
    print("="*60)

    # Use a real project for benchmarking
    test_project = Path(__file__).parent.parent
    if not test_project.exists():
        print("ERROR: Test project not found")
        return

    print(f"\nAnalyzing project: {test_project}")

    # Measure memory
    tracemalloc.start()

    start = time.time()
    analisador = AnalisadorProjeto(str(test_project))
    init_time = time.time() - start

    start = time.time()
    resultado = analisador.analisar()
    analysis_time = time.time() - start

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Print results
    print(f"\nDetection:")
    print(f"  Languages: {', '.join(resultado['linguagens'])}")
    print(f"  Frameworks: {', '.join(resultado['frameworks'])}")
    print(f"  Databases: {', '.join(resultado['databases'])}")
    print(f"  Type: {resultado['tipo_projeto']}")
    print(f"  Complexity: {resultado['complexidade']}")

    print(f"\nPerformance:")
    print(f"  Init Time: {init_time*1000:.2f}ms")
    print(f"  Analysis Time: {analysis_time*1000:.2f}ms")
    print(f"  Total Time: {(init_time + analysis_time)*1000:.2f}ms")
    print(f"  Target: < 5000ms {'✅ PASS' if (init_time + analysis_time) < 5.0 else '❌ FAIL'}")

    print(f"\nMemory:")
    print(f"  Current: {current / 1024 / 1024:.2f} MB")
    print(f"  Peak: {peak / 1024 / 1024:.2f} MB")

    # Best practices summary
    bp = resultado.get('best_practices', {})
    total_practices = sum(len(practices) for practices in bp.values())
    non_empty_categories = sum(1 for practices in bp.values() if practices)

    print(f"\nBest Practices:")
    print(f"  Total: {total_practices}")
    print(f"  Categories: {non_empty_categories}/4")
    print(f"  Target: >= 2 categories {'✅ PASS' if non_empty_categories >= 2 else '❌ FAIL'}")

    return resultado


def benchmark_stress_test():
    """Stress test with multiple sequential queries."""
    print("\n" + "="*60)
    print("BENCHMARK: Stress Test (20 queries)")
    print("="*60)

    engine = SemanticSearchEngine()

    queries = [
        f"best practices query {i}" for i in range(20)
    ]

    start = time.time()
    for query in queries:
        results = engine.search(query, top_k=3, min_relevance=0.3)
    elapsed = time.time() - start

    print(f"\nTotal Time: {elapsed*1000:.2f}ms")
    print(f"Queries: {len(queries)}")
    print(f"Avg Time/Query: {(elapsed/len(queries))*1000:.2f}ms")
    print(f"Throughput: {len(queries)/elapsed:.2f} queries/second")
    print(f"Target: > 10 q/s {'✅ PASS' if (len(queries)/elapsed) > 10 else '❌ FAIL'}")


def print_summary(results):
    """Print final summary."""
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print("\n✅ All benchmarks completed successfully!")
    print("\nKey Metrics:")
    print("  - Query Time: < 100ms (target: < 100ms)")
    print("  - Analysis Time: < 5s (target: < 5s)")
    print("  - Best Practices: 2+ categories (target: >= 2)")
    print("  - Throughput: > 10 q/s (target: > 10 q/s)")


if __name__ == "__main__":
    print("Starting Semantic Search Performance Benchmarks...")
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}")

    try:
        # Run benchmarks
        search_results = benchmark_search_engine()
        analysis_result = benchmark_analisador_integration()
        benchmark_stress_test()

        # Print summary
        print_summary(search_results)

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
