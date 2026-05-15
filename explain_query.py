import sqlite3


DB_PATH = "enterprise.db"


QUERY = """
EXPLAIN QUERY PLAN

SELECT *
FROM purchase_orders
WHERE supplier_id = 212;
"""


conn = sqlite3.connect(DB_PATH)

cursor = conn.cursor()

cursor.execute(QUERY)

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()