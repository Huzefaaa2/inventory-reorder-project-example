# Build the daily inventory snapshot

[daily_reorder.sql](daily_reorder.sql) sums eligible open order lines by date, warehouse and SKU before joining them to stock. The window runs from the snapshot date through day +2 inclusive.

The `daily_reorder_snapshot` view keeps on-hand, reserved and inbound units beside the calculated availability and shortage. A complete purchase-order feed with no eligible lines contributes zero units. The sample assumes all three input feeds arrived.

[Run the full example](../README.md)
