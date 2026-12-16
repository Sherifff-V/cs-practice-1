"""Create the four Matplotlib figures from source.csv."""
from __future__ import annotations
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from load_data import load_rows
from analysis import group_average, annual_average

def main() -> None:
    rows = load_rows(); out = ROOT / "charts"; out.mkdir(exist_ok=True)
    years = annual_average(rows, "lifeExp")
    fig, ax = plt.subplots(figsize=(9, 5)); ax.plot(list(years), list(years.values()), marker="o")
    ax.set(title="Global average life expectancy over time", xlabel="Year", ylabel="Life expectancy (years)"); ax.grid(alpha=.25)
    fig.savefig(out / "life_expectancy_by_year.png", dpi=160, bbox_inches="tight"); plt.close(fig)
    groups = group_average(rows, "continent", "lifeExp"); names = sorted(groups)
    fig, ax = plt.subplots(figsize=(8, 5)); ax.bar(names, [groups[n] for n in names]); ax.set_ylim(bottom=0)
    ax.set(title="Average life expectancy by continent", xlabel="Continent", ylabel="Life expectancy (years)")
    fig.savefig(out / "life_expectancy_by_continent.png", dpi=160, bbox_inches="tight"); plt.close(fig)
    values = [float(r["lifeExp"]) for r in rows]
    fig, ax = plt.subplots(figsize=(8, 5)); ax.hist(values, bins=24, edgecolor="white")
    ax.set(title="Distribution of country-year life expectancy", xlabel="Life expectancy (years)", ylabel="Number of observations")
    fig.savefig(out / "life_expectancy_distribution.png", dpi=160, bbox_inches="tight"); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 5))
    for continent in sorted(groups):
        subset = [r for r in rows if r["continent"] == continent]
        ax.scatter([float(r["gdpPercap"]) for r in subset], [float(r["lifeExp"]) for r in subset], label=continent, alpha=.55, s=18)
    ax.set_xscale("log"); ax.set(title="Income and life expectancy by country-year", xlabel="GDP per capita (international $; log scale)", ylabel="Life expectancy (years)")
    ax.legend(title="Continent", fontsize="small"); fig.savefig(out / "income_vs_life_expectancy.png", dpi=160, bbox_inches="tight"); plt.close(fig)
if __name__ == "__main__": main()
