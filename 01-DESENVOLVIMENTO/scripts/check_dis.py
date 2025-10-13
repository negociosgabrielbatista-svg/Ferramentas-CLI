#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Check DIS Database Structure
Analyzes the DIS SQLite database to prepare for ChromaDB indexing.
"""

import sys
import sqlite3
from pathlib import Path

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

dis_db_path = Path("data/dis/documentation.db")
if not dis_db_path.exists():
    print(f"[ERROR] DIS database not found at: {dis_db_path}")
    exit(1)

print(f"[OK] DIS database found: {dis_db_path}")
print(f"[INFO] Size: {dis_db_path.stat().st_size / (1024*1024):.2f} MB")

# Connect and analyze
conn = sqlite3.connect(dis_db_path)
cursor = conn.cursor()

# Get table list
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print(f"\n[INFO] Tables found: {len(tables)}")
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
    count = cursor.fetchone()[0]
    print(f"  - {table[0]}: {count:,} rows")

# Check main content tables
content_tables = ['documentation_content', 'technical_concepts', 'code_samples',
                  'howtos_tutorials', 'api_reference', 'design_patterns']

print(f"\n[INFO] Content breakdown:")
total_docs = 0
for table in content_tables:
    try:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        total_docs += count
        if count > 0:
            print(f"  - {table}: {count:,} docs")
    except sqlite3.OperationalError:
        pass

print(f"\n[SUMMARY] Total content documents: {total_docs:,}")

# Check if embeddings exist
cursor.execute("SELECT COUNT(*) FROM content_embeddings")
embeddings_count = cursor.fetchone()[0]
print(f"[INFO] Existing embeddings: {embeddings_count:,}")

# Sample from documentation_content
print(f"\n[INFO] Sample from documentation_content:")
cursor.execute("PRAGMA table_info(documentation_content)")
schema = cursor.fetchall()
print(f"  Schema: {[col[1] for col in schema]}")

cursor.execute("SELECT * FROM documentation_content LIMIT 1")
sample = cursor.fetchone()
if sample:
    print(f"  Sample row: {sample[:5]}...")  # First 5 fields

conn.close()
print(f"\n[OK] DIS analysis complete!")
print(f"[NEXT] Ready to create ChromaDB index")
