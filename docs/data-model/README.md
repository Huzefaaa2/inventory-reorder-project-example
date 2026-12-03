# Inventory Reorder model and KPIs

**Inventory** holds one row per snapshot date, warehouse and SKU. **Item** holds a unique warehouse–SKU pair and filters Inventory through a one-to-many relationship. The model builds its key from the warehouse code length, warehouse code and SKU. Quantity measures appear only at item level. Counting warehouse–SKU pairs remains meaningful across warehouses.

```mermaid
flowchart TD
  S["Stock and reorder policy"] --> F["SQL daily inventory snapshot"]
  P["Open PO lines due within 2 days"] --> F
  F --> I["Inventory by date, warehouse and SKU"]
  D["Item directory"] -->|Warehouse and SKU key| I
  B["Batch publication record"] -->|Published snapshot date| M["DAX measures"]
  I --> M
```

**Batch** is a disconnected selector. Measures take the latest selected review day, look up its published snapshot and filter the fact table to that date. Clearing the slicer selects the latest review day. A late feed points back to a prior snapshot. A missing batch produces blank amounts or counts.

| Metric | Business definition and filter behavior | Unit | Definition owner |
| --- | --- | --- | --- |
| Stocked items | Count all warehouse–SKU rows in the published snapshot and warehouse filter | Warehouse–SKU pairs | Warehouse operations |
| Items to review | Count rows with a positive gap. A complete snapshot with no shortages shows 0 | Warehouse–SKU pairs | Buying lead |
| Available | On hand − reserved + eligible inbound. Open PO lines due from snapshot day through day +2 inclusive qualify | SKU stocking units | Inventory analyst |
| Gap | Greater of zero and reorder point − available. Show only positive gaps, descending, with SKU ascending for ties | SKU stocking units | Buying lead |
| On hand, reserved, eligible inbound, reorder point | Show the SQL inputs for one warehouse–SKU so the buyer can explain the gap | SKU stocking units | Warehouse operations |
| Refresh status, snapshot date, last complete load UTC | Read the publication record for the review day. The timestamp belongs to the accepted snapshot, including when a later feed is stale | Status, date and UTC time | Data engineering |

[Editable model](../../powerbi/InventoryReorder.SemanticModel/model.bim) · [Acceptance checks](../../powerbi/tests/README.md) · [Report story](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11)
