CREATE VIEW eligible_inbound AS
SELECT as_of, warehouse_id, sku, SUM(remaining_qty) AS eligible_units
FROM po_lines
WHERE status = 'open'
  AND remaining_qty > 0
  AND due_date BETWEEN as_of AND date(as_of, '+2 days')
GROUP BY as_of, warehouse_id, sku;

-- Group incoming lines first so joining them does not multiply on-hand stock.
CREATE VIEW daily_reorder_snapshot AS
WITH balances AS (
    SELECT s.as_of, s.warehouse_id, s.sku, s.on_hand, s.reserved,
           COALESCE(i.eligible_units, 0) AS eligible_inbound,
           p.reorder_point
    FROM stock AS s
    JOIN policy AS p USING (as_of, warehouse_id, sku)
    LEFT JOIN eligible_inbound AS i USING (as_of, warehouse_id, sku)
), availability AS (
    SELECT *, on_hand - reserved + eligible_inbound AS available
    FROM balances
)
SELECT *, MAX(0, reorder_point - available) AS gap
FROM availability;
