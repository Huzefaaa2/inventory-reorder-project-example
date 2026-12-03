-- Rank items within each cutoff and warehouse. Equal gaps sort by SKU.
SELECT as_of, warehouse_id, sku, on_hand, reserved,
       eligible_inbound, available, reorder_point, gap
FROM daily_reorder_snapshot
WHERE gap > 0
ORDER BY as_of, warehouse_id, gap DESC, sku;
