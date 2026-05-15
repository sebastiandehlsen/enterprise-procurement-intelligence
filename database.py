import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "enterprise.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"


def create_connection():
    return sqlite3.connect(DB_PATH)


def create_database():
    conn = create_connection()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = file.read()

    conn.executescript(schema)

    conn.commit()
    conn.close()

    print("Database created successfully")


if __name__ == "__main__":
    create_database()