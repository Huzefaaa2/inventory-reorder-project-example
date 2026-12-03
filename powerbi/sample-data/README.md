# Fictional report inputs

| File | Grain | Purpose |
| --- | --- | --- |
| [daily-inventory.csv](daily-inventory.csv) | One snapshot date, warehouse and SKU | All stocked items, including those at or above policy |
| [batches.csv](batches.csv) | One review day | Accepted snapshot date, publication time in UTC and feed status |

The latest day comes from the repository’s [SQL walkthrough](../../sql/README.md). Earlier days reuse the fixture to demonstrate freshness. The healthy-day variant sets stock to its reorder point with zero reservations and no inbound. Batch dates and times are fictional. A stale record points to an earlier accepted snapshot. A missing record leaves the snapshot and time blank.

Run `python powerbi/tests/check_sample.py` from the repository root to compare the CSVs with the SQL. To rebuild them after an intentional fixture change, use `python powerbi/tests/check_sample.py --write`, review the diff, and refresh Desktop.

[Open the report](../README.md) · [Expected results](../tests/README.md)
