DROP TABLE IF EXISTS procurement_events;
DROP TABLE IF EXISTS invoices;
DROP TABLE IF EXISTS purchase_orders;
DROP TABLE IF EXISTS suppliers;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL,
    location TEXT NOT NULL
);

CREATE TABLE suppliers (
    supplier_id INTEGER PRIMARY KEY,
    supplier_name TEXT NOT NULL,
    cvr_number TEXT,
    country TEXT NOT NULL,
    risk_score INTEGER NOT NULL
);

CREATE TABLE purchase_orders (
    order_id INTEGER PRIMARY KEY,
    supplier_id INTEGER NOT NULL,
    department_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    amount REAL NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id),
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE invoices (
    invoice_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    invoice_date TEXT NOT NULL,
    amount REAL NOT NULL,
    paid_status TEXT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES purchase_orders(order_id)
);

CREATE TABLE procurement_events (
    event_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    event_type TEXT NOT NULL,
    event_timestamp TEXT NOT NULL,
    user_role TEXT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES purchase_orders(order_id)
);