# Source contracts and target schema

**Document owner** · Data engineer  
**Status** · Fictional pilot example for team review  
**Related work** · [#6 Design the warehouse-SKU snapshot and source contracts](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/6) · [#8 Build the daily reorder list](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/8) · [#9 Build a replayable inventory and inbound snapshot](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/9) · [#10 Test the inclusive two-day inbound window](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/10)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| Source and owner | Grain and natural key | Columns, types and null rules | Timing and failure policy |
| --- | --- | --- | --- |
| [system, contact] | [one row per …] | [field, type, null or default] | [cutoff, version and response] |

Define target grain, primary key, join cardinality, time zone, units, transformation, classification, retention, lineage and replay strategy. Trace a sample from source to published row.

## Worked example · Inventory reorder pilot

| Source / owner | Grain / key | Required fields | Contract |
| --- | --- | --- | --- |
| Warehouse / inventory owner | Date × warehouse × SKU | as_of DATE, warehouse_id TEXT, sku TEXT, on_hand INT, reserved INT | One row per active stocked SKU. Units match the policy. Quantities required. |
| Purchasing / PO owner | Snapshot date × po_line_id | as_of DATE, po_line_id TEXT, warehouse_id TEXT, sku TEXT, status TEXT, due_date DATE, remaining_qty INT | Open positive remaining quantities only. Require a complete feed even if it contains zero eligible lines. |
| Policy / planning lead | Date × warehouse × SKU | as_of DATE, warehouse_id TEXT, sku TEXT, reorder_point INT | One effective policy per inventory key and cutoff. Missing or duplicate policy blocks publication. |

**Target** · `daily_reorder_snapshot(as_of, warehouse_id, sku, on_hand, reserved, eligible_inbound, reorder_point, available, gap, batch_id)`. The first three columns form the primary key. Quantities are integers in the SKU’s stocking unit. No eligible inbound after a complete PO feed gives zero. A missing feed is an error. Retain each source manifest and the batch ID for replay. Pilot retention assumption is 30 daily snapshots, subject to owner review.

```mermaid
erDiagram
  INVENTORY ||--|| DAILY_SNAPSHOT : supplies
  POLICY ||--|| DAILY_SNAPSHOT : sets_threshold
  DAILY_SNAPSHOT ||--o{ PO_LINE : groups_eligible_lines
  DAILY_SNAPSHOT {
    date as_of PK
    string warehouse_id PK
    string sku PK
    int available
    int gap
    string batch_id
  }
```

**Trace** · At WH1 for SKU A, 12 on hand less 4 reserved plus 2 eligible inbound gives 10 available. Threshold 15 minus 10 gives a gap of 5. Aggregate multiple eligible lines before joining. Deduplicate line IDs at the cutoff or reject conflicting records.

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
