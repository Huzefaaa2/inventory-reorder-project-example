# Inventory Reorder acceptance checks

## Check the data

From the repository root, run the existing SQL test and the report input check. Both use Python 3 and its standard library.

```sh
python examples/check_fixture.py
python powerbi/tests/check_sample.py
```

The second command rebuilds the expected CSV contents in memory and compares them to the committed files. [Shortlist SQL](../../sql/reports/reorder_shortlist.sql) · [Warehouse summary SQL](../../sql/reports/warehouse_summary.sql)

## Check the report

[Open the project and refresh](../README.md). Test each row below and clear location filters between cases. In Desktop’s **DAX query view**, run each block in [acceptance.dax](acceptance.dax) separately to reproduce the result from the semantic model.

| Review day and filter | Expected result | What it verifies |
| --- | --- | --- |
| 2026-11-30, WH1 | Three stocked, two to review. Order is C then A | Largest shortage appears first |
| 2026-11-30, SKU C | 2 on hand − 5 reserved + 0 inbound = −3 available. Point 10, gap 13 | Negative available stock remains visible |
| 2026-11-30, SKU A | 12 − 4 + 2 = 10 available. Point 15, gap 5 | Two open PO lines qualify, including one due on day +2 |
| 2026-11-30, SKU B | 15 available equals point 15. Absent from shortlist, included in stocked count | Exact threshold never triggers |
| 2026-11-29, WH1 | Stale, snapshot 2026-11-28, load 2026-11-28 07:21 UTC, same two gaps | Retained data carries its original timestamp |
| 2026-11-27, WH1 | Fresh, three stocked, zero to review, empty shortlist, load 07:19 UTC | Complete delivery with zero exceptions |
| 2026-11-26, WH1 | Missing, blank counts and timestamp, empty shortlist | Failed delivery is distinguishable from healthy stock |

## Record the result

In [reconciliation task #12](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/12), record the commit, Desktop version, review day, filters, expected value, actual value, tester, date and pass/fail. Attach the output or a screenshot. Log a discrepancy against the report story and rerun the affected cases. The business reviewer records the release decision in [UAT story #14](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/14).

[Data model and definitions](../../docs/data-model/README.md) · [Report story](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11)
