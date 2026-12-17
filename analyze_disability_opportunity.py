
from pathlib import Path

import pandas as pd

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = (
    PROJECT_DIR / "clean_data" /
    "oregon_county_disability.csv"
)

OUTPUT_FILE = (
    PROJECT_DIR / "clean_data" /
    "oregon_county_disability_analysis.csv"
)

# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

df = pd.read_csv(INPUT_FILE)

# --------------------------------------------------
# 3. DEFINE AGE GROUPS
# --------------------------------------------------

age_groups = {
    "under_18": {
        "disability": "any_disability_under_18",
        "no_disability": "no_disability_under_18",
    },
    "18_64": {
        "disability": "any_disability_18_64",
        "no_disability": "no_disability_18_64",
    },
    "65_plus": {
        "disability": "any_disability_65_plus",
        "no_disability": "no_disability_65_plus",
    },
}

# --------------------------------------------------
# 4. VALIDATE REQUIRED DATA
# --------------------------------------------------

required_columns = ["county", "total_population"]

for group in age_groups.values():
    required_columns.extend(group.values())

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

if df["county"].isna().any():
    raise ValueError("Missing county names.")

if df["county"].duplicated().any():
    raise ValueError("Duplicate county records.")

# --------------------------------------------------
# 5. CALCULATE AGE-GROUP DISABILITY SHARES
# --------------------------------------------------

for age_group, columns in age_groups.items():

    disability_column = columns["disability"]
    no_disability_column = columns["no_disability"]

    denominator = (
        df[disability_column] +
        df[no_disability_column]
    )

    if denominator.isna().any() or (denominator <= 0).any():
        raise ValueError(
            f"Invalid denominator for {age_group}."
        )

    df[f"{age_group}_population_universe"] = denominator

    df[f"{age_group}_disability_share_pct"] = (
        df[disability_column] / denominator * 100
    )

# --------------------------------------------------
# 6. CALCULATE OVERALL DISABILITY SHARE
# --------------------------------------------------

disability_columns = [
    columns["disability"]
    for columns in age_groups.values()
]

no_disability_columns = [
    columns["no_disability"]
    for columns in age_groups.values()
]

df["any_disability_total"] = (
    df[disability_columns].sum(axis=1)
)

df["disability_population_universe_total"] = (
    df[disability_columns].sum(axis=1)
    + df[no_disability_columns].sum(axis=1)
)

df["overall_disability_share_pct"] = (
    df["any_disability_total"]
    / df["disability_population_universe_total"]
    * 100
)

# --------------------------------------------------
# 7. CHECK SOURCE POPULATION RECONCILIATION
# --------------------------------------------------

df["source_total_difference"] = (
    df["disability_population_universe_total"]
    - df["total_population"]
)

# Preserve all original RSE warning flags.
# Do not remove or reinterpret these flags.

# --------------------------------------------------
# 8. SORT RESULTS
# --------------------------------------------------

df = df.sort_values(
    "overall_disability_share_pct",
    ascending=False
).reset_index(drop=True)

# --------------------------------------------------
# 9. SAVE ANALYSIS DATA
# --------------------------------------------------

df.to_csv(OUTPUT_FILE, index=False)

# --------------------------------------------------
# 10. DISPLAY RESULTS
# --------------------------------------------------

print("DISABILITY ANALYSIS COMPLETED")
print("------------------------------")

print("Counties analyzed:", df["county"].nunique())

print("\nOVERALL DISABILITY SHARE")
print(
    df[
        [
            "county",
            "any_disability_total",
            "disability_population_universe_total",
            "overall_disability_share_pct",
        ]
    ].head(10).to_string(index=False)
)

print("\nAGE-GROUP DISABILITY SHARES")

for age_group in age_groups:

    column = f"{age_group}_disability_share_pct"

    print(f"\n{age_group.upper()}")

    print(
        df[["county", column]]
        .sort_values(column, ascending=False)
        .head(10)
        .to_string(index=False)
    )

print("\nSOURCE TOTAL RECONCILIATION")
print(
    "Maximum absolute difference:",
    df["source_total_difference"].abs().max()
)

print("\nOUTPUT FILE:")
print(OUTPUT_FILE)
