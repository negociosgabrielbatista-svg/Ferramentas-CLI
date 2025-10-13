#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Setup ChromaDB for Semantic Search
Creates ChromaDB collection and configures embeddings.
"""

import sys
from pathlib import Path

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

print("[INFO] Setting up ChromaDB...")

try:
    import chromadb
    from chromadb.utils import embedding_functions
except ImportError:
    print("[ERROR] ChromaDB not installed. Run: pip install chromadb sentence-transformers")
    exit(1)

# Create persistent ChromaDB client
chromadb_path = Path("data/chromadb")
chromadb_path.mkdir(parents=True, exist_ok=True)

print(f"[INFO] ChromaDB path: {chromadb_path}")

client = chromadb.PersistentClient(path=str(chromadb_path))

# Configure embedding function (sentence-transformers)
print("[INFO] Configuring embedding function: all-MiniLM-L6-v2")
print("[INFO] This will download the model (~90MB) on first run...")

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create or get collection
collection_name = "dis_documentation"
print(f"[INFO] Creating collection: {collection_name}")

try:
    # Try to get existing collection
    collection = client.get_collection(
        name=collection_name,
        embedding_function=embedding_function
    )
    print(f"[OK] Collection exists with {collection.count()} documents")
except:
    # Create new collection
    collection = client.create_collection(
        name=collection_name,
        embedding_function=embedding_function,
        metadata={"description": "DIS Documentation for Semantic Search"}
    )
    print(f"[OK] Collection created: {collection_name}")

print(f"\n[SUCCESS] ChromaDB setup complete!")
print(f"[INFO] Collection: {collection_name}")
print(f"[INFO] Documents: {collection.count()}")
print(f"[INFO] Embedding model: all-MiniLM-L6-v2 (384 dimensions)")
print(f"\n[NEXT] Run 'python scripts/index_dis.py' to index documents")
