"""CSV loading helpers for the Gapminder project."""
from __future__ import annotations
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "source.csv"
def load_rows(path: Path = DATA_PATH) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {"country", "year", "pop", "continent", "lifeExp", "gdpPercap"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError(f"CSV must contain columns: {', '.join(sorted(required))}")
        rows = [r for r in reader if all(r.get(k, "").strip() for k in required)]
    if not rows: raise ValueError("The source CSV contains no complete data rows.")
    return rows
