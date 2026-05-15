import sqlite3
import random
from datetime import datetime, timedelta


DB_PATH = "enterprise.db"


DEPARTMENTS = [
    ("Logistics", "Ballerup"),
    ("Procurement", "Hvidovre"),
    ("Operations", "Karup"),
    ("IT", "Ballerup"),
    ("Finance", "Copenhagen")
]


COUNTRIES = [
    "Denmark",
    "Germany",
    "Sweden",
    "Norway",
    "Netherlands"
]


ORDER_STATUSES = [
    "Created",
    "Approved",
    "Rejected",
    "Completed"
]


PAID_STATUSES = [
    "Paid",
    "Pending",
    "Overdue"
]


EVENT_TYPES = [
    "Created",
    "Reviewed",
    "Approved",
    "InvoiceReceived",
    "Completed"
]


USER_ROLES = [
    "Analyst",
    "Manager",
    "Controller",
    "Buyer",
    "System"
]


def random_date():
    start = datetime(2023, 1, 1)
    offset = random.randint(0, 730)

    return (
        start + timedelta(days=offset)
    ).strftime("%Y-%m-%d")


def insert_departments(cursor):
    cursor.executemany(
        """
        INSERT INTO departments (
            department_name,
            location
        )
        VALUES (?, ?)
        """,
        DEPARTMENTS
    )


def insert_suppliers(cursor, amount=500):
    suppliers = []

    for i in range(1, amount + 1):
        suppliers.append(
            (
                f"Supplier_{i}",
                f"{random.randint(10000000,99999999)}",
                random.choice(COUNTRIES),
                random.randint(1, 100)
            )
        )

    cursor.executemany(
        """
        INSERT INTO suppliers (
            supplier_name,
            cvr_number,
            country,
            risk_score
        )
        VALUES (?, ?, ?, ?)
        """,
        suppliers
    )


def insert_orders(cursor, amount=50000):
    orders = []

    for _ in range(amount):
        orders.append(
            (
                random.randint(1, 500),
                random.randint(1, 5),
                random_date(),
                round(random.uniform(500, 250000), 2),
                random.choice(ORDER_STATUSES)
            )
        )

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
        orders
    )


def insert_invoices(cursor, amount=50000):
    invoices = []

    for order_id in range(1, amount + 1):
        invoices.append(
            (
                order_id,
                random_date(),
                round(random.uniform(500, 250000), 2),
                random.choice(PAID_STATUSES)
            )
        )

    cursor.executemany(
        """
        INSERT INTO invoices (
            order_id,
            invoice_date,
            amount,
            paid_status
        )
        VALUES (?, ?, ?, ?)
        """,
        invoices
    )


def insert_events(cursor, orders=50000):
    events = []

    for order_id in range(1, orders + 1):

        event_count = random.randint(3, 7)

        for _ in range(event_count):
            events.append(
                (
                    order_id,
                    random.choice(EVENT_TYPES),
                    random_date(),
                    random.choice(USER_ROLES)
                )
            )

    cursor.executemany(
        """
        INSERT INTO procurement_events (
            order_id,
            event_type,
            event_timestamp,
            user_role
        )
        VALUES (?, ?, ?, ?)
        """,
        events
    )


def generate():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("Creating departments...")
    insert_departments(cursor)

    print("Creating suppliers...")
    insert_suppliers(cursor)

    print("Creating orders...")
    insert_orders(cursor)

    print("Creating invoices...")
    insert_invoices(cursor)

    print("Creating process events...")
    insert_events(cursor)

    conn.commit()
    conn.close()

    print("Enterprise data created successfully")


if __name__ == "__main__":
    generate()