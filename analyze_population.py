
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. FILE PATHS AND SETTINGS
# --------------------------------------------------

input_file = Path("raw_data/oregon_county_population_forecasts.xlsx")
output_file = Path("clean_data/county_population_2025_2035.csv")

analysis_years = [2025, 2035]

older_age_groups = [
    "65-69",
    "70-74",
    "75-79",
    "80-84",
    "85+"
]

# --------------------------------------------------
# 2. LOAD AND VALIDATE SOURCE DATA
# --------------------------------------------------

if not input_file.exists():
    raise FileNotFoundError(f"Source file not found: {input_file}")

df = pd.read_excel(
    input_file,
    sheet_name="age_specific_combined_results"
)

required_columns = [
    "YEAR",
    "COUNTY",
    "AGE5",
    "POPULATION"
]

missing_columns = set(required_columns) - set(df.columns)

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

# --------------------------------------------------
# 3. FILTER ANALYSIS YEARS
# --------------------------------------------------

df = df[df["YEAR"].isin(analysis_years)].copy()

if df.empty:
    raise ValueError("No records found for the selected years.")

if df[required_columns].isnull().any().any():
    raise ValueError("Missing values detected in required columns.")

# --------------------------------------------------
# 4. CALCULATE TOTAL POPULATION
# --------------------------------------------------

total = (
    df.groupby(["YEAR", "COUNTY"])["POPULATION"]
    .sum()
    .reset_index(name="total_population")
)

# --------------------------------------------------
# 5. CALCULATE POPULATION AGED 65+
# --------------------------------------------------

older = (
    df[df["AGE5"].isin(older_age_groups)]
    .groupby(["YEAR", "COUNTY"])["POPULATION"]
    .sum()
    .reset_index(name="population_65_plus")
)

# --------------------------------------------------
# 6. COMBINE AND CALCULATE PERCENTAGE
# --------------------------------------------------

result = total.merge(
    older,
    on=["YEAR", "COUNTY"],
    how="left",
    validate="one_to_one"
)

if result["population_65_plus"].isnull().any():
    raise ValueError("Some county/year groups have no 65+ age-group records.")

if (result["total_population"] <= 0).any():
    raise ValueError("Total population must be greater than zero.")

result["population_65_plus_pct"] = (
    result["population_65_plus"]
    / result["total_population"]
    * 100
).round(2)

# --------------------------------------------------
# 7. EXPORT RESULTS
# --------------------------------------------------

output_file.parent.mkdir(parents=True, exist_ok=True)

result = result.sort_values(
    ["YEAR", "COUNTY"]
).reset_index(drop=True)

result.to_csv(output_file, index=False)

# --------------------------------------------------
# 8. REPORT RESULTS
# --------------------------------------------------

print("POPULATION ANALYSIS COMPLETE")
print("Counties:", result["COUNTY"].nunique())
print("Years:", sorted(result["YEAR"].unique()))
print("Records:", len(result))
print("Output:", output_file)

print("\nSUMMARY BY YEAR:")

print(
    result.groupby("YEAR")[
        ["total_population", "population_65_plus"]
    ].sum().to_string()
)
