
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "clean_data" / "county_population_2025_2035.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load population data
df = pd.read_csv(DATA_FILE)

# Select the 10 largest counties by 2035 population
largest_counties = (
    df[df["YEAR"] == 2035]
    .nlargest(10, "total_population")["COUNTY"]
)

chart_data = df[df["COUNTY"].isin(largest_counties)]

pivot = chart_data.pivot(
    index="COUNTY",
    columns="YEAR",
    values="total_population"
)

pivot = pivot.sort_values(2035)

# Create chart
ax = pivot.plot(
    kind="barh",
    figsize=(12, 8),
    width=0.75
)

ax.set_title(
    "Population Comparison: 2025 vs. 2035",
    fontsize=16,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Population")
ax.set_ylabel("Oregon County")

ax.legend(title="Forecast Year")
ax.grid(axis="x", linestyle="--", alpha=0.4)

plt.figtext(
    0.5,
    0.01,
    "Top 10 counties among 35 counties in the PSU dataset. "
    "Multnomah County is excluded.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.04, 1, 1])

# Save chart
output_file = OUTPUT_DIR / "population_comparison_2025_2035.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")
plt.close()

print("POPULATION VISUALIZATION COMPLETE")
print(f"Counties displayed: {len(pivot)}")
print(f"Chart saved to: {output_file}")
