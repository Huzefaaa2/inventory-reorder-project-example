# Read the buyer’s reports

[reorder_shortlist.sql](reorder_shortlist.sql) shows only shortages, ranks them by gap within each date and warehouse, and uses SKU to break ties. C is short 13 units, A is short 5, and B is exactly at its reorder point.

[warehouse_summary.sql](warehouse_summary.sql) counts how many stocked items need review. WH1 should show 2 of 3 items.

[Run the full example](../README.md)
