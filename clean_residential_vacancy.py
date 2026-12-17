
from pathlib import Path
import pandas as pd

# Project directories
BASE_DIR = Path(__file__).resolve().parent
SOURCE_FILE = BASE_DIR / "raw_data" / "oregon_residential_vacancy_report.xlsx"
CLEAN_DIR = BASE_DIR / "clean_data"
OUTPUT_DIR = BASE_DIR / "outputs"

CLEAN_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Read the official ODDS vacancy report.
# The first Excel row contains the report update date.
df = pd.read_excel(
    SOURCE_FILE,
    sheet_name="Vacancy Report",
    header=0,
    skiprows=[0]
)

# Standardize provider type capitalization and spacing.
provider_type_map = {
    "adult 24-hour residential": "Adult 24-Hour Residential",
    "adult foster care": "Adult Foster Care",
    "supported living": "Supported Living",
}

df["Provider Type"] = (
    df["Provider Type"]
    .astype("string")
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.casefold()
    .map(provider_type_map)
)

# Convert numerical fields without replacing missing values with zero.
for column in ["Current Vacancies", "Licensed Bed Capacity"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Add an explicit indicator for missing vacancy information.
df["Vacancy Data Status"] = df["Current Vacancies"].apply(
    lambda value: "Missing" if pd.isna(value) else "Reported"
)

# Clean text fields while preserving missing values.
for column in df.select_dtypes(include=["object", "string"]).columns:
    df[column] = df[column].apply(
        lambda value: value.strip() if isinstance(value, str) else value
    )

# Save cleaned provider-level data.
clean_file = CLEAN_DIR / "oregon_residential_vacancy_clean.csv"
df.to_csv(clean_file, index=False)

# Summarize by county.
county_summary = (
    df.groupby("County Name", dropna=False)
    .agg(
        provider_records=("Provider Name", "size"),
        reported_vacancy_records=("Current Vacancies", "count"),
        missing_vacancy_records=(
            "Current Vacancies", lambda x: x.isna().sum()),
        reported_vacancies=("Current Vacancies", "sum"),
        reported_bed_capacity=("Licensed Bed Capacity", "sum"),
    )
    .reset_index()
)

county_file = OUTPUT_DIR / "residential_vacancy_by_county.csv"
county_summary.to_csv(county_file, index=False)

# Summarize by provider type.
provider_summary = (
    df.groupby("Provider Type", dropna=False)
    .agg(
        provider_records=("Provider Name", "size"),
        reported_vacancy_records=("Current Vacancies", "count"),
        missing_vacancy_records=(
            "Current Vacancies", lambda x: x.isna().sum()),
        reported_vacancies=("Current Vacancies", "sum"),
        reported_bed_capacity=("Licensed Bed Capacity", "sum"),
    )
    .reset_index()
)

provider_file = OUTPUT_DIR / "residential_vacancy_by_provider_type.csv"
provider_summary.to_csv(provider_file, index=False)

# Print validation results.
print("RESIDENTIAL VACANCY DATA CLEANING COMPLETED")
print("-------------------------------------------")
print("Provider records:", len(df))
print("Counties:", df["County Name"].nunique())
print("Missing vacancy values:", df["Current Vacancies"].isna().sum())
print("Reported vacancies:", df["Current Vacancies"].sum())
print("Missing bed capacity values:", df["Licensed Bed Capacity"].isna().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\nPROVIDER TYPE SUMMARY")
print(provider_summary.to_string(index=False))

print("\nFILES CREATED")
print(clean_file)
print(county_file)
print(provider_file)
