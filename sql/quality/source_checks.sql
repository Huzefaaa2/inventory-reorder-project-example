-- Check the stock keys before the inner join to policy can hide a missing match.
CREATE VIEW source_violations AS
SELECT 'Missing policy' AS problem, s.as_of, s.warehouse_id, s.sku
FROM stock AS s
LEFT JOIN policy AS p USING (as_of, warehouse_id, sku)
WHERE p.sku IS NULL;
