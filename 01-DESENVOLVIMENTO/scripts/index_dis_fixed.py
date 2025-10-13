#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Index DIS Database into ChromaDB - FIXED VERSION
Reads all documents from DIS and creates semantic embeddings.
"""

import sys
import sqlite3
from pathlib import Path
from tqdm import tqdm
import time

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

print("[INFO] Starting DIS indexing into ChromaDB...")

# Import ChromaDB
try:
    import chromadb
    from chromadb.utils import embedding_functions
except ImportError:
    print("[ERROR] ChromaDB not installed")
    exit(1)

# Connect to DIS database
dis_db_path = Path("data/dis/documentation.db")
if not dis_db_path.exists():
    print(f"[ERROR] DIS database not found: {dis_db_path}")
    exit(1)

print(f"[OK] DIS database found: {dis_db_path}")

conn = sqlite3.connect(dis_db_path)
cursor = conn.cursor()

# Get ChromaDB collection
chromadb_path = Path("data/chromadb")
client = chromadb.PersistentClient(path=str(chromadb_path))

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="dis_documentation",
    embedding_function=embedding_function
)

print(f"[INFO] Current collection size: {collection.count()} documents")

# Define content tables to index - SCHEMAS CORRETOS
content_tables = {
    'documentation_content': {'content': 'cleaned_content', 'id_col': 'source_id'},
    'technical_concepts': {'content': 'detailed_explanation', 'id_col': 'doc_content_id'},
    'code_samples': {'content': 'code_snippet', 'id_col': 'doc_content_id'},  # FIXED: code_snippet
    'howtos_tutorials': {'content': 'steps', 'id_col': 'doc_content_id'},  # FIXED: steps
    'api_reference': {'content': 'description', 'id_col': 'doc_content_id'}
}

total_indexed = 0
batch_size = 100

for table_name, config in content_tables.items():
    print(f"\n[INFO] Processing table: {table_name}")

    content_column = config['content']
    id_column = config['id_col']

    # Get total count
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    total_count = cursor.fetchone()[0]

    if total_count == 0:
        print(f"[SKIP] No documents in {table_name}")
        continue

    print(f"[INFO] Found {total_count:,} documents")

    # Process in batches
    offset = 0
    with tqdm(total=total_count, desc=f"Indexing {table_name}") as pbar:
        while offset < total_count:
            # Fetch batch
            query = f"""
                SELECT id, {id_column}, {content_column}
                FROM {table_name}
                WHERE {content_column} IS NOT NULL
                  AND LENGTH({content_column}) > 10
                LIMIT {batch_size} OFFSET {offset}
            """
            cursor.execute(query)
            batch = cursor.fetchall()

            if not batch:
                break

            # Prepare for ChromaDB
            ids = [f"{table_name}_{row[0]}" for row in batch]
            documents = [str(row[2])[:5000] for row in batch]  # Limit to 5000 chars
            metadatas = [
                {
                    "table": table_name,
                    "ref_id": row[1],
                    "doc_id": row[0]
                }
                for row in batch
            ]

            # Add to ChromaDB
            try:
                collection.add(
                    ids=ids,
                    documents=documents,
                    metadatas=metadatas
                )
                total_indexed += len(batch)
                pbar.update(len(batch))
            except Exception as e:
                print(f"\n[WARNING] Error indexing batch: {e}")
                # Continue with next batch

            offset += batch_size

            # Small delay to avoid overwhelming the system
            time.sleep(0.1)

conn.close()

print(f"\n[SUCCESS] Indexing complete!")
print(f"[SUMMARY] Total documents indexed: {total_indexed:,}")
print(f"[INFO] Collection size: {collection.count():,}")
print(f"\n[NEXT] Ready to use semantic search!")
print(f"[TEST] Try: python -c \"from src.search.semantic_engine import SemanticSearchEngine; engine = SemanticSearchEngine(); print(engine.search('vector database best practices'))\"")
