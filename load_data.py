import csv
import sqlite3
from pathlib import Path
ROOT = Path(__file__).resolve().parent
with sqlite3.connect(ROOT / "retail.db") as conn:
    conn.executescript((ROOT / "sql/schema.sql").read_text())
    for table in ("customers", "products", "orders", "order_items"):
        with (ROOT / "data" / f"{table}.csv").open(newline="") as f:
            rows = list(csv.reader(f))
        cols = len(rows[0])
        conn.executemany(f"INSERT INTO {table} VALUES ({','.join(['?'] * cols)})", rows[1:])
print("Created retail.db with four tables")
