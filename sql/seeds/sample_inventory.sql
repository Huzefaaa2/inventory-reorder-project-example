INSERT INTO stock (as_of, warehouse_id, sku, on_hand, reserved) VALUES
    ('2026-11-30', 'WH1', 'A', 12, 4),
    ('2026-11-30', 'WH1', 'B', 15, 0),
    ('2026-11-30', 'WH1', 'C',  2, 5);

INSERT INTO policy (as_of, warehouse_id, sku, reorder_point) VALUES
    ('2026-11-30', 'WH1', 'A', 15),
    ('2026-11-30', 'WH1', 'B', 15),
    ('2026-11-30', 'WH1', 'C', 10);

INSERT INTO po_lines (as_of, po_line_id, warehouse_id, sku, status, due_date, remaining_qty) VALUES
    ('2026-11-30', '1', 'WH1', 'A', 'open',   '2026-11-30',  1),
    ('2026-11-30', '2', 'WH1', 'A', 'open',   '2026-12-02',  1),
    ('2026-11-30', '3', 'WH1', 'A', 'open',   '2026-12-03', 40),
    ('2026-11-30', '4', 'WH1', 'A', 'closed', '2026-12-01', 50),
    ('2026-11-30', '5', 'WH1', 'A', 'open',   '2026-11-29', 60);
