"""Check the committed Power BI CSVs against the repository SQL, or rebuild them with --write."""
import argparse
import csv
import io
import sqlite3
from pathlib import Path

POWERBI = Path(__file__).resolve().parents[1]
SQL = POWERBI.parent / "sql"
DATA = POWERBI / "sample-data"


def read_sql(path):
    return (SQL / path).read_text(encoding="utf-8")


def render(header, rows):
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue()

def snapshots(db):
    for path in ("schema/create_tables.sql", "seeds/sample_inventory.sql",
                 "transformations/daily_reorder.sql", "quality/source_checks.sql"):
        db.executescript(read_sql(path))
    assert not db.execute("SELECT * FROM source_violations").fetchall()
    ordered = "SELECT * FROM daily_reorder_snapshot ORDER BY as_of, warehouse_id, sku"
    cursor = db.execute(ordered)
    header = [field[0] for field in cursor.description]
    current = cursor.fetchall()
    shortlist = read_sql("reports/reorder_shortlist.sql")
    assert [(r[2], r[-1]) for r in db.execute(shortlist)] == [("C", 13), ("A", 5)]
    assert db.execute(read_sql("reports/warehouse_summary.sql")).fetchall() == [
        ("2026-11-30", "WH1", 3, 2)]
    earlier = [("2026-11-28", *r[1:]) for r in current]
    # Create a complete, zero-shortage control with the same three stocked SKUs.
    db.execute("""UPDATE stock SET reserved = 0, on_hand = (
        SELECT reorder_point FROM policy WHERE policy.as_of = stock.as_of
        AND policy.warehouse_id = stock.warehouse_id AND policy.sku = stock.sku)""")
    db.execute("DELETE FROM po_lines")
    assert not db.execute(shortlist).fetchall()
    healthy = [("2026-11-27", *r[1:]) for r in db.execute(ordered)]
    batches = [
        ("2026-11-26", "", "", "MISSING"),
        ("2026-11-27", "2026-11-27", "2026-11-27 07:19", "COMPLETE"),
        ("2026-11-28", "2026-11-28", "2026-11-28 07:21", "COMPLETE"),
        ("2026-11-29", "2026-11-28", "2026-11-28 07:21", "STALE"),
        ("2026-11-30", "2026-11-30", "2026-11-30 07:18", "COMPLETE"),
    ]
    return "daily-inventory.csv", header, healthy + earlier + current, batches

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="rebuild the two demo CSVs")
    args = parser.parse_args()
    with sqlite3.connect(":memory:") as db:
        filename, header, facts, batches = snapshots(db)
    fact_days = {r[0] for r in facts}
    accepted = {(day, stamp) for day, snap, stamp, state in batches
                if state == "COMPLETE" and snap == day}
    for day, snap, stamp, state in batches:
        if state == "MISSING":
            assert not snap and not stamp and day not in fact_days
        else:
            assert snap in fact_days and (snap, stamp) in accepted
            if state == "STALE":
                assert snap < day and day not in fact_days
    files = {filename: render(header, facts),
             "batches.csv": render(["review_day", "published_day", "published_utc", "state"], batches)}
    for name, expected in files.items():
        path = DATA / name
        if args.write:
            path.write_bytes(expected.encode("utf-8"))
        elif path.read_text(encoding="utf-8") != expected:
            raise SystemExit(f"{name} differs from the SQL fixture. Review the change and rebuild.")
    print(f"PASS | {len(facts)} fact rows | {len(batches)} review days | {', '.join(files)}")


if __name__ == "__main__":
    main()
