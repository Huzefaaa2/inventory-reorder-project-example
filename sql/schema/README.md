# Create the inventory source tables

[create_tables.sql](create_tables.sql) defines stock balances, reorder policies and purchase order lines. Stock and policy use one row per date, warehouse and SKU. Purchase orders use one row per date and line ID so multiple orders can belong to the same item.

[Run the full example](../README.md)
