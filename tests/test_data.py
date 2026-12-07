import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def test_csv_counts():
    for name, expected in (("customers",100),("products",30),("orders",500)):
        with (ROOT / "data" / f"{name}.csv").open() as f:
            assert len(list(csv.DictReader(f))) == expected
