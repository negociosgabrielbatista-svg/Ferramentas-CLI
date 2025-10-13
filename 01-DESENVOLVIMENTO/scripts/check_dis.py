"""
Check DIS Database Stats
Temporary script to analyze DIS database structure.
"""

import sqlite3
from pathlib import Path

# Connect to DIS
dis_db_path = Path("01-DESENVOLVIMENTO/data/dis/documentation.db")
if not dis_db_path.exists():
    print(f"❌ DIS database not found at: {dis_db_path}")
    exit(1)

conn = sqlite3.connect(dis_db_path)
cursor = conn.cursor()

# Get tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cursor.fetchall()]
print(f"✅ DIS Database found!")
print(f"📋 Tables: {tables}")

# Get total docs
cursor.execute("SELECT COUNT(*) FROM documents")
total = cursor.fetchone()[0]
print(f"\n📊 Total documents: {total}")

# Get docs by tool
cursor.execute("SELECT tool, COUNT(*) as count FROM documents GROUP BY tool ORDER BY count DESC")
tools = cursor.fetchall()
print(f"\n🔧 Documents by tool:")
for tool, count in tools:
    print(f"  - {tool}: {count} docs")

# Get sample doc
cursor.execute("SELECT id, tool, type, content FROM documents LIMIT 1")
sample = cursor.fetchone()
if sample:
    print(f"\n📄 Sample document:")
    print(f"  ID: {sample[0]}")
    print(f"  Tool: {sample[1]}")
    print(f"  Type: {sample[2]}")
    print(f"  Content (first 200 chars): {sample[3][:200]}...")

# Get schema
cursor.execute("PRAGMA table_info(documents)")
schema = cursor.fetchall()
print(f"\n📐 Documents table schema:")
for col in schema:
    print(f"  - {col[1]} ({col[2]})")

conn.close()
print(f"\n✅ Analysis complete!")
