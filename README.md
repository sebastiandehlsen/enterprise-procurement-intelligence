![Enterprise Procurement Intelligence](assets/cover.png)

# Enterprise Procurement Intelligence

A Python + SQL project designed to simulate enterprise procurement workflows, process analytics, compliance monitoring, and anomaly detection on large-scale relational datasets.

This project was built to demonstrate practical SQL engineering, query optimization, business analytics, and process intelligence use cases inspired by real enterprise digitalization environments.

---

# Project Goals

This project demonstrates:

- Relational database design
- SQL analytics on large datasets
- Query optimization using indexes
- Execution plan analysis
- Data quality validation
- Procurement anomaly detection
- Process intelligence use cases
- Python-driven data generation and automation

---

# Tech Stack

- Python 3
- SQLite
- SQL
- VS Code

---

# Dataset Overview

Simulated enterprise procurement environment containing:

| Table | Description |
|-------|-------------|
| departments | Business units |
| suppliers | Supplier master data |
| purchase_orders | Procurement transactions |
| invoices | Financial transactions |
| procurement_events | Process events |

Generated data:

- 500 suppliers
- 50,000 purchase orders
- 50,000 invoices
- 200,000+ process events

---

# SQL Features Demonstrated

## Aggregations

Examples:

- Total spend by supplier
- Spend by department
- Overdue invoices

## Window Functions

Examples:

- Supplier ranking by order value

## Query Optimization

Implemented:

- Index creation
- Query benchmarking
- Execution plan validation

Example:

```sql
SEARCH purchase_orders USING INDEX idx_supplier
```

## Joins

Examples:

- Supplier risk + spend analysis
- Missing invoice detection

## Compliance Monitoring

Examples:

- Weekend approvals
- Missing invoices
- Split purchase detection

---

# Business Use Cases

## 1. High Risk Supplier Detection

Identify suppliers with:

- Risk score > 90
- High transaction volumes

## 2. Spend Analytics

Analyze:

- Department spend
- Supplier spend

## 3. Split Purchase Detection

Detect suspicious procurement behavior:

Example:

5 purchase orders on same date under approval threshold.

## 4. Compliance Monitoring

Detect:

- Weekend approvals
- Missing invoices

## 5. Data Quality Validation

Detect:

- Missing relationships
- Incomplete procurement records

---

# Project Structure

```txt
enterprise-procurement-intelligence/
│
├── database.py
├── generate_data.py
├── queries.py
├── performance_test.py
├── explain_query.py
├── apply_indexes.py
├── inject_anomalies.py
│
├── sql/
│   ├── schema.sql
│   └── indexes.sql
│
└── README.md
```

---

# Example Results

Example anomaly detection:

```txt
SPLIT PURCHASE DETECTION

(1, '2024-06-15', 5, 235000.0)
```

Example query optimization:

```txt
SEARCH purchase_orders USING INDEX idx_supplier
```

---

# Key Learnings

This project demonstrates how SQL can be used beyond basic querying and become part of:

- Enterprise automation
- Process mining
- Audit analytics
- Data engineering
- Digital transformation

---

# Author

Sebastian Dehlsen