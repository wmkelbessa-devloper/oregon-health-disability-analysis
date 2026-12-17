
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
    / "oregon_residential_vacancy_clean.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# 2. LOAD AND VALIDATE DATA
# --------------------------------------------------

df = pd.read_csv(DATA_FILE)

required_columns = [
    "County Name",
    "Provider Type",
    "Current Vacancies",
    "Provider Name",
]

missing = [
    column for column in required_columns
    if column not in df.columns
]

if missing:
    raise ValueError(f"Missing columns: {missing}")

if len(df) != 299:
    raise ValueError("Expected 299 provider records.")

if df["Provider Name"].isna().any():
    raise ValueError("Provider names are missing.")

if df["Current Vacancies"].isna().sum() != 12:
    raise ValueError("Unexpected number of missing vacancy values.")

# --------------------------------------------------
# 3. PREPARE COUNTY SUMMARY
# --------------------------------------------------

county_data = (
    df.groupby("County Name")
    .agg(
        provider_records=("Provider Name", "size"),
        reported_vacancies=("Current Vacancies", "sum"),
        reported_vacancy_records=("Current Vacancies", "count"),
        missing_vacancy_records=("Current Vacancies",
                                 lambda x: x.isna().sum()),
    )
    .reset_index()
)

county_data = county_data.sort_values(
    "reported_vacancies",
    ascending=False
)

# --------------------------------------------------
# 4. CHART 1: REPORTED VACANCIES BY COUNTY
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(20, 10))

bars = ax.bar(
    county_data["County Name"],
    county_data["reported_vacancies"],
    width=0.7
)

ax.bar_label(
    bars,
    fmt="%.0f",
    padding=3,
    fontsize=9
)

ax.set_title(
    "Reported DD Residential Vacancies by Oregon County",
    fontsize=19,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Oregon County", fontsize=13)
ax.set_ylabel("Provider-Reported Vacancies", fontsize=13)

ax.tick_params(axis="x", labelrotation=65, labelsize=9)
ax.tick_params(axis="y", labelsize=10)

ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)

ax.set_ylim(
    0,
    county_data["reported_vacancies"].max() * 1.20
)

fig.text(
    0.5,
    0.015,
    "Source: Oregon ODHS/ODDS Residential Vacancy Report, "
    "updated December 11, 2026. "
    "Provider-reported values only; missing values are not zero. "
    "13 counties represented; not statewide coverage.",
    ha="center",
    fontsize=8
)

fig.subplots_adjust(bottom=0.23, top=0.88)

output_file = OUTPUT_DIR / "residential_vacancies_by_county.png"

fig.savefig(output_file, dpi=300, bbox_inches="tight")
plt.close(fig)

print(f"CREATED: {output_file.name}")

# --------------------------------------------------
# 5. CHART 2: PROVIDER RECORDS BY COUNTY
# --------------------------------------------------

county_providers = county_data.sort_values(
    "provider_records",
    ascending=False
)

fig, ax = plt.subplots(figsize=(20, 10))

bars = ax.bar(
    county_providers["County Name"],
    county_providers["provider_records"],
    width=0.7
)

ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=9)

ax.set_title(
    "ODDS Residential Provider Records by Oregon County",
    fontsize=19,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Oregon County", fontsize=13)
ax.set_ylabel("Provider Records", fontsize=13)

ax.tick_params(axis="x", labelrotation=65, labelsize=9)
ax.tick_params(axis="y", labelsize=10)

ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)

ax.set_ylim(
    0,
    county_providers["provider_records"].max() * 1.20
)

fig.text(
    0.5,
    0.015,
    "Source: Oregon ODHS/ODDS Residential Vacancy Report, "
    "updated December 11, 2026. "
    "Provider records in the published report; "
    "13 counties represented.",
    ha="center",
    fontsize=8
)

fig.subplots_adjust(bottom=0.23, top=0.88)

output_file = OUTPUT_DIR / "residential_providers_by_county.png"

fig.savefig(output_file, dpi=300, bbox_inches="tight")
plt.close(fig)

print(f"CREATED: {output_file.name}")

# --------------------------------------------------
# 6. CHART 3: PROVIDER TYPE AND DATA COMPLETENESS
# --------------------------------------------------

provider_data = (
    df.groupby("Provider Type")
    .agg(
        reported=("Current Vacancies", "count"),
        missing=("Current Vacancies",
                 lambda x: x.isna().sum()),
    )
    .reset_index()
)

provider_data["provider_records"] = (
    provider_data["reported"] + provider_data["missing"]
)

fig, ax = plt.subplots(figsize=(13, 8))

bars_reported = ax.bar(
    provider_data["Provider Type"],
    provider_data["reported"],
    label="Vacancy value reported"
)

bars_missing = ax.bar(
    provider_data["Provider Type"],
    provider_data["missing"],
    bottom=provider_data["reported"],
    label="Vacancy value missing"
)

ax.bar_label(
    bars_reported,
    fmt="%.0f",
    label_type="center",
    fontsize=10
)

ax.bar_label(
    bars_missing,
    fmt="%.0f",
    label_type="center",
    fontsize=9
)

ax.set_title(
    "ODDS Provider Records and Vacancy Data Completeness",
    fontsize=18,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Provider Type", fontsize=12)
ax.set_ylabel("Provider Records", fontsize=12)

ax.tick_params(axis="x", rotation=15, labelsize=10)

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.set_axisbelow(True)

fig.text(
    0.5,
    0.015,
    "Source: Oregon ODHS/ODDS Residential Vacancy Report, "
    "updated December 11, 2026. "
    "Missing vacancy values do not mean zero vacancies.",
    ha="center",
    fontsize=8
)

fig.subplots_adjust(bottom=0.20, top=0.87)

output_file = OUTPUT_DIR / "residential_vacancy_data_completeness.png"

fig.savefig(output_file, dpi=300, bbox_inches="tight")
plt.close(fig)

print(f"CREATED: {output_file.name}")

print("\nALL RESIDENTIAL VACANCY CHARTS CREATED SUCCESSFULLY")
