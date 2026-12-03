# Inventory reorder exceptions in SQL

Trace a warehouse item from stock and incoming orders to the buyer’s morning shortlist. All sample records are fictional.

## Run the example

From the repository root, run the following command with Python 3.8 or later. It uses the built-in SQLite engine and a new in-memory database on every run.

```sh
python3 examples/check_fixture.py
```

The buyer sees C first with a 13-unit shortage, then A with a 5-unit shortage. B is at its reorder point. The warehouse summary shows 2 of 3 stocked items need review. The runner also checks the last eligible inbound date and a missing policy.

## Explore the SQL

| Folder | What to look for |
| --- | --- |
| [schema/](schema/README.md) | Create the stock, policy and order-line tables. |
| [seeds/](seeds/README.md) | Load a one-warehouse example with three items. |
| [transformations/](transformations/README.md) | Sum inbound units and calculate available stock. |
| [quality/](quality/README.md) | Find stock keys that have no reorder policy. |
| [reports/](reports/README.md) | Read the buyer’s shortlist and the warehouse summary. |

To explore in a SQLite editor, open an empty database. Run the schema, seed, transformation and source-check scripts in that order, in the same connection. Run `SELECT * FROM source_violations;` and resolve any returned rows before running the report queries.

[Source contracts and target schema](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki/04-Source-contracts-and-target-schema) · [Cutoff test #10](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/10) · [Buyer shortlist story #11](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11)
