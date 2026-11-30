"""Run with Python 3.8+; all rows are fictional and SQLite runs in memory."""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE stock(day TEXT, wh TEXT, sku TEXT, on_hand INTEGER, reserved INTEGER,
                   PRIMARY KEY(day, wh, sku));
CREATE TABLE policy(day TEXT, wh TEXT, sku TEXT, point INTEGER,
                    PRIMARY KEY(day, wh, sku));
CREATE TABLE po(day TEXT, line_id TEXT, wh TEXT, sku TEXT, state TEXT, due TEXT,
                remaining INTEGER, PRIMARY KEY(day, line_id));
INSERT INTO stock VALUES ('2026-11-30','WH1','A',12,4), ('2026-11-30','WH1','B',15,0),
                         ('2026-11-30','WH1','C',2,5);
INSERT INTO policy VALUES ('2026-11-30','WH1','A',15), ('2026-11-30','WH1','B',15),
                          ('2026-11-30','WH1','C',10);
INSERT INTO po VALUES
 ('2026-11-30','1','WH1','A','open','2026-11-30',1),
 ('2026-11-30','2','WH1','A','open','2026-12-02',1),
 ('2026-11-30','3','WH1','A','open','2026-12-03',40),
 ('2026-11-30','4','WH1','A','closed','2026-12-01',50),
 ('2026-11-30','5','WH1','A','open','2026-11-29',60);
CREATE VIEW balances AS
 WITH inbound AS (
   SELECT day, wh, sku, SUM(remaining) AS units FROM po
   WHERE state='open' AND remaining>0 AND due BETWEEN day AND date(day,'+2 day')
   GROUP BY day, wh, sku
 )
 SELECT s.day, s.wh, s.sku, p.point, COALESCE(i.units,0) AS inbound,
        s.on_hand-s.reserved+COALESCE(i.units,0) AS available
 FROM stock s JOIN policy p USING(day,wh,sku) LEFT JOIN inbound i USING(day,wh,sku);
""")

def shortlist():
    missing = db.execute("""
      SELECT 1 FROM stock s LEFT JOIN policy p USING(day,wh,sku)
      WHERE p.sku IS NULL LIMIT 1
    """).fetchone()
    if missing:
        raise ValueError("Missing policy")
    return db.execute("""
        SELECT sku, inbound, available, point-available AS gap FROM balances
        WHERE available<point ORDER BY gap DESC, sku
    """).fetchall()

expected = [('C', 0, -3, 13), ('A', 2, 10, 5)]
assert shortlist() == expected
# Both units arriving on day +2 still qualify, exactly as in the task brief.
db.execute("UPDATE po SET due='2026-12-02' WHERE line_id='1'")
assert shortlist() == expected
assert db.execute("SELECT COUNT(*) FROM balances").fetchone()[0] == 3
assert db.execute("SELECT available=point FROM balances WHERE sku='B'").fetchone()[0] == 1
db.execute("DELETE FROM policy WHERE sku='B'")
try:
    shortlist()
except ValueError as exc:
    assert str(exc) == "Missing policy"
else:
    raise AssertionError("Missing policy passed")
print("PASS: C gap 13, A gap 5, B at threshold excluded. Cutoff, join grain and missing-policy checks passed.")
