
import pandas as pd

file_path = "raw_data/oregon_county_disability_estimates.xlsx"

# Row 7 contains the actual column headers
df = pd.read_excel(
    file_path,
    sheet_name="D_A3",
    header=7,
    dtype=str
)

print("CORRECTED DATASET")
print("-----------------")

print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 RECORDS:")
print(df.head().to_string(index=False))

print("\nCOUNTY NAMES:")
print(df["County"].tolist())

print("\nSTATE PREFIX COUNTS:")
print(
    df["County"].str.extract(r"^([A-Z]{2}):")[0]
    .value_counts()
)

print("\nMISSING VALUES:")
print(df.isna().sum())
