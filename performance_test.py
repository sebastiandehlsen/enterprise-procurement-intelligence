import sqlite3
import time


DB_PATH = "enterprise.db"


TEST_QUERY = """
SELECT *
FROM purchase_orders
WHERE supplier_id = 212;
"""


def run_test():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    start = time.perf_counter()

    cursor.execute(TEST_QUERY)
    rows = cursor.fetchall()

    end = time.perf_counter()

    print(f"Rows found: {len(rows)}")
    print(f"Execution time: {end - start:.6f} seconds")

    conn.close()


if __name__ == "__main__":
    run_test()