
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. PROJECT SETTINGS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    PROJECT_DIR
    / "clean_data"
    / "county_population_2025_2035.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# 2. LOAD AND VALIDATE DATA
# --------------------------------------------------

df = pd.read_csv(DATA_FILE)

required_columns = [
    "YEAR",
    "COUNTY",
    "total_population",
    "population_65_plus",
]

missing = [
    column for column in required_columns
    if column not in df.columns
]

if missing:
    raise ValueError(f"Missing columns: {missing}")

df["YEAR"] = pd.to_numeric(df["YEAR"], errors="raise")
df["total_population"] = pd.to_numeric(
    df["total_population"], errors="raise"
)
df["population_65_plus"] = pd.to_numeric(
    df["population_65_plus"], errors="raise"
)

if df.duplicated(["COUNTY", "YEAR"]).any():
    raise ValueError("Duplicate county/year records found.")

if (df["total_population"] <= 0).any():
    raise ValueError("Invalid population denominator.")

years = {2025, 2035}

if set(df["YEAR"].unique()) != years:
    raise ValueError("Expected population data for 2025 and 2035.")

print("DATA VALIDATION PASSED")
print(f"Counties: {df['COUNTY'].nunique()}")
print(f"Records: {len(df)}")

# --------------------------------------------------
# 3. PREPARE COUNTY DATA
# --------------------------------------------------

pivot = df.pivot(
    index="COUNTY",
    columns="YEAR",
    values="total_population"
).sort_index()

age_pivot = df.pivot(
    index="COUNTY",
    columns="YEAR",
    values="population_65_plus"
).sort_index()

if pivot[[2025, 2035]].isna().any().any():
    raise ValueError("Missing county population values.")

if age_pivot[[2025, 2035]].isna().any().any():
    raise ValueError("Missing age 65+ values.")

# --------------------------------------------------
# 4. CHART ONE: POPULATION GROWTH %
# --------------------------------------------------

growth = (
    (pivot[2035] - pivot[2025])
    / pivot[2025]
    * 100
).sort_index()

fig, ax = plt.subplots(figsize=(22, 10))

bars = ax.bar(
    growth.index,
    growth.values,
    width=0.7
)

ax.bar_label(
    bars,
    fmt="%.1f%%",
    padding=3,
    fontsize=8
)

ax.set_title(
    "Oregon County Population Growth: 2025–2035",
    fontsize=19,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Oregon County", fontsize=13)
ax.set_ylabel("Population Growth (%)", fontsize=13)

ax.tick_params(axis="x", labelrotation=70, labelsize=9)
ax.tick_params(axis="y", labelsize=10)

ax.axhline(0, linewidth=0.8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)

ax.set_ylim(
    min(0, growth.min() * 1.15),
    max(1, growth.max() * 1.20)
)

fig.text(
    0.5,
    0.015,
    "Source: PSU Population Research Center. "
    "35 counties represented; Multnomah County excluded.",
    ha="center",
    fontsize=9
)

fig.subplots_adjust(bottom=0.25, top=0.88)

growth_file = (
    OUTPUT_DIR
    / "county_population_growth_percentage_2025_2035.png"
)

fig.savefig(growth_file, dpi=300, bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------
# 5. CHART TWO: POPULATION AGED 65+ %
# --------------------------------------------------

age_share = age_pivot.div(pivot) * 100

fig, ax = plt.subplots(figsize=(24, 11))

positions = range(len(age_share))
width = 0.38

bars_2025 = ax.bar(
    [p - width / 2 for p in positions],
    age_share[2025].values,
    width,
    label="2025"
)

bars_2035 = ax.bar(
    [p + width / 2 for p in positions],
    age_share[2035].values,
    width,
    label="2035"
)

ax.bar_label(
    bars_2025,
    fmt="%.1f%%",
    padding=2,
    fontsize=7,
    rotation=90
)

ax.bar_label(
    bars_2035,
    fmt="%.1f%%",
    padding=2,
    fontsize=7,
    rotation=90
)

ax.set_title(
    "Oregon County Population Aged 65+: 2025 vs. 2035",
    fontsize=19,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Oregon County", fontsize=13)
ax.set_ylabel("Population Aged 65+ (%)", fontsize=13)

ax.set_xticks(list(positions))
ax.set_xticklabels(
    age_share.index,
    rotation=70,
    ha="right",
    fontsize=9
)

ax.legend(title="Year", fontsize=11)
ax.tick_params(axis="y", labelsize=10)

ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)

ax.set_ylim(
    0,
    age_share.max().max() * 1.25
)

fig.text(
    0.5,
    0.015,
    "Source: PSU Population Research Center. "
    "35 counties represented; Multnomah County excluded.",
    ha="center",
    fontsize=9
)

fig.subplots_adjust(bottom=0.25, top=0.88)

age_file = (
    OUTPUT_DIR
    / "county_population_65_plus_percentage_2025_2035.png"
)

fig.savefig(age_file, dpi=300, bbox_inches="tight")
plt.close(fig)

# --------------------------------------------------
# 6. COMPLETION REPORT
# --------------------------------------------------

print("\nVISUALIZATION COMPLETE")
print(f"Counties analyzed: {len(growth)}")

print("\nCHART 1:")
print(growth_file)

print("\nCHART 2:")
print(age_file)

print("\nAVERAGE POPULATION GROWTH:")
print(f"{growth.mean():.2f}%")

print("\nAVERAGE AGE 65+ SHARE:")
print(age_share.mean().round(2).to_string())
