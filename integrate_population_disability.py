
from pathlib import Path

import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

POPULATION_FILE = (
    PROJECT_DIR / "clean_data" /
    "county_population_2025_2035.csv"
)

DISABILITY_FILE = (
    PROJECT_DIR / "clean_data" /
    "oregon_county_disability.csv"
)

OUTPUT_DIR = PROJECT_DIR / "clean_data"
OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = (
    OUTPUT_DIR /
    "oregon_population_disability_integrated.csv"
)

# --------------------------------------------------
# 2. LOAD DATA AND CLARIFY COLUMN NAMES
# --------------------------------------------------

population = pd.read_csv(POPULATION_FILE)
disability = pd.read_csv(DISABILITY_FILE)

# IMPORTANT:
# These datasets contain two different population totals.
#
# 1. Population forecast total:
#    Projected county population for 2025 or 2035.
#
# 2. Disability source total:
#    The 2024 ACS five-year source-reported population
#    for the civilian noninstitutionalized population.
#
# Rename them before merging to prevent pandas from
# creating confusing names such as total_population_x
# and total_population_y.

population = population.rename(
    columns={
        "total_population": "forecast_total_population"
    }
)

disability = disability.rename(
    columns={
        "total_population": "disability_source_total_2024"
    }
)

# Standardize county names before matching.

population["COUNTY"] = population["COUNTY"].str.strip()
disability["county"] = disability["county"].str.strip()

# --------------------------------------------------
# 3. CHECK COUNTY COVERAGE
# --------------------------------------------------

population_counties = set(population["COUNTY"])
disability_counties = set(disability["county"])

matching_counties = (
    population_counties & disability_counties
)

disability_only = (
    disability_counties - population_counties
)

print("COUNTY COMPATIBILITY")
print("--------------------")
print("Population counties:", len(population_counties))
print("Disability counties:", len(disability_counties))
print("Matching counties:", len(matching_counties))
print("Disability-only counties:", sorted(disability_only))

if len(matching_counties) != 35:
    raise ValueError("Unexpected county matching count.")

# --------------------------------------------------
# 4. VALIDATE POPULATION DATA
# --------------------------------------------------

if population.duplicated(["COUNTY", "YEAR"]).any():
    raise ValueError("Duplicate county/year population records.")

if population["COUNTY"].isna().any():
    raise ValueError("Missing county names in population data.")

# --------------------------------------------------
# 5. VALIDATE DISABILITY DATA
# --------------------------------------------------

if disability["county"].duplicated().any():
    raise ValueError("Duplicate disability county records.")

if disability["county"].isna().any():
    raise ValueError("Missing county names in disability data.")

# --------------------------------------------------
# 6. MATCH THE 35 COUNTIES
# --------------------------------------------------

population_matched = population[
    population["COUNTY"].isin(matching_counties)
].copy()

disability_matched = disability[
    disability["county"].isin(matching_counties)
].copy()

# --------------------------------------------------
# 7. MERGE DATASETS
# --------------------------------------------------

# Each county has two population forecast years.
# Each county has one 2024 disability estimate record.
# A many-to-one merge is therefore expected.

integrated = population_matched.merge(
    disability_matched,
    left_on="COUNTY",
    right_on="county",
    how="inner",
    validate="many_to_one"
)

integrated = integrated.drop(columns=["county"])

integrated = integrated.sort_values(
    ["COUNTY", "YEAR"]
).reset_index(drop=True)

# --------------------------------------------------
# 8. FINAL VALIDATION
# --------------------------------------------------

expected_records = 35 * 2

if len(integrated) != expected_records:
    raise ValueError(
        f"Expected {expected_records} records, "
        f"received {len(integrated)}."
    )

if integrated.duplicated(["COUNTY", "YEAR"]).any():
    raise ValueError("Duplicate records after integration.")

# Confirm the renamed columns exist.

required_columns = [
    "forecast_total_population",
    "disability_source_total_2024"
]

missing_columns = [
    column for column in required_columns
    if column not in integrated.columns
]

if missing_columns:
    raise ValueError(
        f"Missing expected columns: {missing_columns}"
    )

# --------------------------------------------------
# 9. SAVE OUTPUT
# --------------------------------------------------

integrated.to_csv(OUTPUT_FILE, index=False)

print("\nINTEGRATION COMPLETED")
print("---------------------")
print("Counties:", integrated["COUNTY"].nunique())
print("Years:", sorted(integrated["YEAR"].unique()))
print("Records:", len(integrated))
print("Output:", OUTPUT_FILE)

print("\nDATASET PREVIEW")
print(integrated.head().to_string(index=False))

print("\nPOPULATION TOTAL COLUMN CHECK")
print("-----------------------------")
print("Forecast total: forecast_total_population")
print("2024 disability source total: disability_source_total_2024")
