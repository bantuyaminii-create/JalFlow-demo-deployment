import os
from pathlib import Path

import psycopg


# Find the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the PostgreSQL schema path
SCHEMA_PATH = BASE_DIR / "schema_postgresql.sql"

# Read the database connection URL
DATABASE_URL = os.environ.get("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL environment variable is not configured."
    )

if not SCHEMA_PATH.exists():
    raise FileNotFoundError(
        f"PostgreSQL schema not found: {SCHEMA_PATH}"
    )

# Read the PostgreSQL schema
schema = SCHEMA_PATH.read_text(encoding="utf-8")

# Connect and initialize the database
with psycopg.connect(DATABASE_URL) as connection:
    connection.execute(schema)

    tables = connection.execute(
        """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
          AND table_type = 'BASE TABLE'
        ORDER BY table_name
        """
    ).fetchall()

print("JalFlow PostgreSQL database initialized successfully!")
print("\nTables created:")

for table in tables:
    print("-", table[0])