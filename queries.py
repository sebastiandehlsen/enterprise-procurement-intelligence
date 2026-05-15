import sqlite3


DB_PATH = "enterprise.db"


def run_query(title, query):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print(f"\n{'=' * 60}")
    print(title)
    print(f"{'=' * 60}")

    cursor.execute(query)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()


# 1
TOP_SUPPLIERS = """
SELECT
    s.supplier_name,
    COUNT(po.order_id) as total_orders,
    ROUND(SUM(po.amount), 2) as total_spend

FROM suppliers s

JOIN purchase_orders po
ON s.supplier_id = po.supplier_id

GROUP BY s.supplier_id

ORDER BY total_spend DESC

LIMIT 10;
"""


# 2
HIGH_RISK_SUPPLIERS = """
SELECT
    supplier_name,
    country,
    risk_score

FROM suppliers

WHERE risk_score >= 90

ORDER BY risk_score DESC;
"""


# 3
DEPARTMENT_SPEND = """
SELECT
    d.department_name,
    ROUND(SUM(po.amount), 2) as total_spend

FROM departments d

JOIN purchase_orders po
ON d.department_id = po.department_id

GROUP BY d.department_id

ORDER BY total_spend DESC;
"""


# 4
OVERDUE_INVOICES = """
SELECT
    COUNT(*)

FROM invoices

WHERE paid_status = 'Overdue';
"""


# 5 (window function = interview candy)
SUPPLIER_RANKING = """
SELECT
    supplier_id,
    amount,

    ROW_NUMBER() OVER(
        PARTITION BY supplier_id
        ORDER BY amount DESC
    ) as ranking

FROM purchase_orders

LIMIT 25;
"""

HIGH_RISK_HIGH_SPEND = """
SELECT
    s.supplier_name,
    s.risk_score,
    ROUND(SUM(po.amount), 2) as total_spend

FROM suppliers s

JOIN purchase_orders po
ON s.supplier_id = po.supplier_id

WHERE s.risk_score >= 90

GROUP BY s.supplier_id

ORDER BY total_spend DESC

LIMIT 20;
"""

SPLIT_PURCHASES = """
SELECT
    supplier_id,
    order_date,
    COUNT(*) as orders_same_day,
    ROUND(SUM(amount), 2) as total_amount

FROM purchase_orders

WHERE amount < 50000

GROUP BY supplier_id, order_date

HAVING COUNT(*) >= 3

ORDER BY total_amount DESC

LIMIT 20;
"""

WEEKEND_ACTIVITY = """
SELECT
    event_type,
    user_role,
    event_timestamp

FROM procurement_events

WHERE strftime('%w', event_timestamp) IN ('0', '6')

LIMIT 25;
"""

SUPPLIERS_WITHOUT_INVOICES = """
SELECT
    po.supplier_id,
    COUNT(*) as missing_invoices

FROM purchase_orders po

LEFT JOIN invoices i
ON po.order_id = i.order_id

WHERE i.invoice_id IS NULL

GROUP BY po.supplier_id

LIMIT 20;
"""


if __name__ == "__main__":

    run_query(
        "TOP SUPPLIERS BY SPEND",
        TOP_SUPPLIERS
    )

    run_query(
        "HIGH RISK SUPPLIERS",
        HIGH_RISK_SUPPLIERS
    )

    run_query(
        "DEPARTMENT SPEND",
        DEPARTMENT_SPEND
    )

    run_query(
        "OVERDUE INVOICES",
        OVERDUE_INVOICES
    )

    run_query(
        "WINDOW FUNCTION RANKING",
        SUPPLIER_RANKING
    )

    run_query(
        "HIGH RISK HIGH SPEND",
        HIGH_RISK_HIGH_SPEND
    )

    run_query(
        "SPLIT PURCHASE DETECTION",
        SPLIT_PURCHASES
    )

    run_query(
        "WEEKEND PROCUREMENT ACTIVITY",
        WEEKEND_ACTIVITY
    )

    run_query(
        "SUPPLIERS WITHOUT INVOICES",
        SUPPLIERS_WITHOUT_INVOICES
    )