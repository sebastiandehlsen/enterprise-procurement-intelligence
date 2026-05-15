import sqlite3


DB_PATH = "enterprise.db"


def inject():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    # 1
    # Split purchases
    split_orders = [

        (1, 1, "2024-06-15", 49000, "Approved"),
        (1, 1, "2024-06-15", 48000, "Approved"),
        (1, 1, "2024-06-15", 47000, "Approved"),
        (1, 1, "2024-06-15", 46000, "Approved"),
        (1, 1, "2024-06-15", 45000, "Approved")

    ]

    cursor.executemany(
        """
        INSERT INTO purchase_orders (
            supplier_id,
            department_id,
            order_date,
            amount,
            status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        split_orders
    )


    # 2
    # Missing invoices

    missing_invoice_orders = [

        (2, 2, "2024-07-01", 125000, "Completed"),
        (2, 2, "2024-07-02", 130000, "Completed"),
        (2, 2, "2024-07-03", 135000, "Completed")

    ]


    cursor.executemany(
        """
        INSERT INTO purchase_orders (
            supplier_id,
            department_id,
            order_date,
            amount,
            status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        missing_invoice_orders
    )


    conn.commit()
    conn.close()

    print("Anomalies injected successfully")


if __name__ == "__main__":
    inject()