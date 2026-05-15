import sqlite3


DB_PATH = "enterprise.db"


def apply_indexes():

    conn = sqlite3.connect(DB_PATH)

    with open("sql/indexes.sql", "r", encoding="utf-8") as file:
        sql = file.read()

    conn.executescript(sql)

    conn.commit()
    conn.close()

    print("Indexes created successfully")


if __name__ == "__main__":
    apply_indexes()