
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

file = Path("clean_data/oregon_county_disability.csv")

if not file.exists():
    raise FileNotFoundError(f"Dataset not found: {file}")

df = pd.read_csv(file)

# --------------------------------------------------
# 2. CHECK REQUIRED COLUMNS
# --------------------------------------------------

disability_columns = [
    "any_disability_under_18",
    "any_disability_18_64",
    "any_disability_65_plus"
]

age_columns = [
    "no_disability_under_18",
    "no_disability_18_64",
    "no_disability_65_plus",
    "any_disability_under_18",
    "any_disability_18_64",
    "any_disability_65_plus"
]

required_columns = (
    ["county", "total_population"]
    + age_columns
)

missing_columns = set(required_columns) - set(df.columns)

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

# --------------------------------------------------
# 3. DATA QUALITY CHECKS
# --------------------------------------------------

print("DISABILITY DATASET VALIDATION")
print("=" * 40)

county_count = df["county"].nunique()
duplicate_count = df["county"].duplicated().sum()
missing_count = df[required_columns].isna().sum().sum()

print("County records:", len(df))
print("Unique counties:", county_count)
print("Duplicate counties:", duplicate_count)
print("Missing required values:", missing_count)

if county_count != 36:
    raise ValueError(f"Expected 36 Oregon counties; found {county_count}.")

if duplicate_count != 0:
    raise ValueError("Duplicate county records detected.")

if missing_count != 0:
    raise ValueError("Missing required values detected.")

# --------------------------------------------------
# 4. CALCULATE DISABILITY ESTIMATES AND RATES
# --------------------------------------------------

df["disability_total"] = df[disability_columns].sum(
    axis=1,
    min_count=3
)

if df["disability_total"].isna().any():
    raise ValueError("Incomplete disability estimates detected.")

if (df["total_population"] <= 0).any():
    raise ValueError("Invalid population denominator detected.")

df["disability_share_noninstitutionalized_pct"] = (
    df["disability_total"]
    / df["total_population"]
    * 100
)

print("\nDISABILITY ESTIMATE SUMMARY")
print("-" * 40)

print("Population represented:", int(df["total_population"].sum()))
print("People with disability estimates:", int(df["disability_total"].sum()))

# --------------------------------------------------
# 5. TOP FIVE COUNTIES
# --------------------------------------------------


# --------------------------------------------------
# 5. TOP FIVE COUNTIES
# --------------------------------------------------

print("\nTOP 5 COUNTIES BY ESTIMATED DISABILITY SHARE")
print("-" * 50)

top_five = (
    df[
        [
            "county",
            "disability_total",
            "disability_share_noninstitutionalized_pct",
        ]
    ]
    .sort_values(
        "disability_share_noninstitutionalized_pct",
        ascending=False,
    )
    .head(5)
)

print(top_five.to_string(index=False))


# --------------------------------------------------
# 6. RSE UNCERTAINTY SUMMARY
# --------------------------------------------------

flag_columns = [
    "any_disability_under_18_rse_flag",
    "any_disability_18_64_rse_flag",
    "any_disability_65_plus_rse_flag"
]

print("\nRSE UNCERTAINTY SUMMARY")
print("-" * 40)

for column in flag_columns:
    if column not in df.columns:
        raise ValueError(f"Missing RSE column: {column}")

    flags = df[column].astype("string").fillna("").str.strip()
    flagged_count = flags.ne("").sum()

    print(f"\n{column}")
    print("Flagged counties:", flagged_count)
    print(flags.value_counts().to_string())

# --------------------------------------------------
# 7. POPULATION RECONCILIATION
# --------------------------------------------------

df["age_group_sum"] = df[age_columns].sum(axis=1)

df["difference"] = (
    df["total_population"] - df["age_group_sum"]
)

exact_matches = (df["difference"] == 0).sum()
differences = (df["difference"] != 0).sum()
max_difference = df["difference"].abs().max()

print("\nPOPULATION RECONCILIATION")
print("-" * 40)

print("Exact matches:", exact_matches)
print("Counties with differences:", differences)
print("Maximum absolute difference:", max_difference)

if max_difference > 1:
    raise ValueError("Population reconciliation exceeds one person.")

print("\nCOUNTIES WITH RECONCILIATION DIFFERENCES")

print(
    df.loc[
        df["difference"] != 0,
        ["county", "total_population", "age_group_sum", "difference"]
    ].to_string(index=False)
)

# --------------------------------------------------
# 8. FINAL RESULT
# --------------------------------------------------

print("\nVALIDATION COMPLETED SUCCESSFULLY")
print("Geographic coverage: 36 Oregon counties")
print("Reference period: 2024 ACS five-year estimates")
print("These are estimates, not future disability projections.")
