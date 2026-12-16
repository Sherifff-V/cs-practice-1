"""Analyze Gapminder observations using Python and NumPy."""
from __future__ import annotations
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from load_data import load_rows

def average(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0

def group_average(rows: list[dict[str, str]], group: str, value: str) -> dict[str, float]:
    buckets: dict[str, list[float]] = defaultdict(list)
    for row in rows: buckets[row[group]].append(float(row[value]))
    return {key: average(vals) for key, vals in buckets.items()}

def annual_average(rows: list[dict[str, str]], value: str) -> dict[int, float]:
    buckets: dict[int, list[float]] = defaultdict(list)
    for row in rows: buckets[int(row["year"])].append(float(row[value]))
    return dict(sorted((y, average(vals)) for y, vals in buckets.items()))

def summarize(rows: list[dict[str, str]]) -> tuple[str, dict[str, float], dict[int, float], dict[str, float]]:
    life = [float(r["lifeExp"]) for r in rows]
    continents = group_average(rows, "continent", "lifeExp")
    years = annual_average(rows, "lifeExp")
    # Derived measure: estimated total GDP = population x GDP per capita.
    derived_gdp = [float(r["pop"]) * float(r["gdpPercap"]) for r in rows]
    totals = {"count": float(len(rows)), "mean_life": average(life), "max_life": max(life), "mean_gdp": average(derived_gdp)}
    return max(continents, key=continents.get), continents, years, totals

def numpy_summary(rows: list[dict[str, str]]) -> str:
    values = np.array([float(r["lifeExp"]) for r in rows], dtype=float)
    table = np.array([[float(r["gdpPercap"]), float(r["lifeExp"])] for r in rows], dtype=float)
    above = values[values > values.mean()]
    return (f"NumPy: lifeExp shape={values.shape}, mean={values.mean():.2f}, max={values.max():.2f}, above_mean={above.size}\n"
            f"NumPy: GDP-per-capita/lifeExp table shape={table.shape}\nFirst 3 rows:\n{table[:3, :2]}")

def render_answers(rows: list[dict[str, str]]) -> str:
    leader, continents, years, totals = summarize(rows)
    lines = [f"Rows read: {int(totals['count'])}", f"Average life expectancy: {totals['mean_life']:.2f} years",
        f"Maximum life expectancy in a country-year: {totals['max_life']:.2f} years",
        f"Continent with highest average life expectancy: {leader} ({continents[leader]:.2f} years)", "Average life expectancy by year:"]
    lines.extend(f"  {y}: {v:.2f} years" for y, v in years.items())
    lines += [f"Europe vs Africa average life expectancy: Europe {continents['Europe']:.2f} years; Africa {continents['Africa']:.2f} years",
        f"Mean estimated GDP per country-year (population x GDP per capita): ${totals['mean_gdp']:,.0f}", "Average life expectancy by continent:"]
    lines.extend(f"  {name}: {value:.2f} years" for name, value in sorted(continents.items()))
    lines += ["", numpy_summary(rows)]
    return "\n".join(lines) + "\n"

def main() -> None:
    output = render_answers(load_rows())
    print(output, end="")
    destination = ROOT / "results" / "answers.txt"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(output, encoding="utf-8")
if __name__ == "__main__": main()


