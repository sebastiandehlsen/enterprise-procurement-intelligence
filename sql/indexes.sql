CREATE INDEX idx_supplier
ON purchase_orders(supplier_id);

CREATE INDEX idx_department
ON purchase_orders(department_id);

CREATE INDEX idx_invoice_status
ON invoices(paid_status);

CREATE INDEX idx_supplier_risk
ON suppliers(risk_score);

CREATE INDEX idx_event_order
ON procurement_events(order_id);