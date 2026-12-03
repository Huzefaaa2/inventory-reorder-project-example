-- Include warehouses with active stock and zero shortages.
SELECT as_of, warehouse_id, COUNT(*) AS stocked_items,
       SUM(CASE WHEN gap > 0 THEN 1 ELSE 0 END) AS items_to_review
FROM daily_reorder_snapshot
GROUP BY as_of, warehouse_id
ORDER BY as_of, warehouse_id;
