"""Run the SQL walkthrough with Python 3.8+ and the standard library."""
from pathlib import Path
import sqlite3

SQL = Path(__file__).resolve().parents[1] / "sql"


def query(path):
    return (SQL / path).read_text(encoding="utf-8")


def check_sources(db):
    violation = db.execute("SELECT problem FROM source_violations LIMIT 1").fetchone()
    if violation:
        raise ValueError(violation[0])


def show_report(db, path):
    rows = db.execute(query(path))
    print(" | ".join(column[0] for column in rows.description))
    for row in rows:
        print(" | ".join(map(str, row)))


def run(db):
    for path in (
        "schema/create_tables.sql",
        "seeds/sample_inventory.sql",
        "transformations/daily_reorder.sql",
        "quality/source_checks.sql",
    ):
        db.executescript(query(path))

    shortlist = query("reports/reorder_shortlist.sql")
    summary = query("reports/warehouse_summary.sql")
    expected = [
        ("2026-11-30", "WH1", "C", 2, 5, 0, -3, 10, 13),
        ("2026-11-30", "WH1", "A", 12, 4, 2, 10, 15, 5),
    ]
    check_sources(db)
    assert db.execute(shortlist).fetchall() == expected
    assert db.execute(summary).fetchall() == [("2026-11-30", "WH1", 3, 2)]
    assert db.execute(
        "SELECT available = reorder_point FROM daily_reorder_snapshot WHERE sku = 'B'"
    ).fetchone() == (1,)
    show_report(db, "reports/reorder_shortlist.sql")
    print()
    show_report(db, "reports/warehouse_summary.sql")

    # Both inbound units still qualify when both lines fall on the last eligible day.
    db.execute("UPDATE po_lines SET due_date = '2026-12-02' WHERE po_line_id = '1'")
    assert db.execute(shortlist).fetchall() == expected

    db.execute("DELETE FROM policy WHERE sku = 'B'")
    try:
        check_sources(db)
    except ValueError as exc:
        assert str(exc) == "Missing policy"
    else:
        raise AssertionError("Missing policy passed")
    print("PASS: C gap 13, A gap 5, B at threshold excluded. Cutoff, join grain and missing-policy checks passed.")


if __name__ == "__main__":
    with sqlite3.connect(":memory:") as connection:
        run(connection)
