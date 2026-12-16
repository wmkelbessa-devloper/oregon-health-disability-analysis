
from pathlib import Path
import csv
import re
from openpyxl import load_workbook

# Project file locations
input_file = Path("raw_data/oregon_county_disability_estimates.xlsx")
output_file = Path("clean_data/oregon_county_disability.csv")

# Load the disability worksheet
workbook = load_workbook(input_file, data_only=True)
sheet = workbook["D_A3"]

# Extract an estimate and its uncertainty marker


def parse_estimate(value):
    if value is None:
        return None, ""

    raw = str(value).strip()
    flag_match = re.search(r"(\*+)$", raw)
    flag = flag_match.group(1) if flag_match else ""

    number = raw.replace(",", "").replace("*", "").strip()

    try:
        return int(number), flag
    except ValueError:
        return None, flag


# Define the output columns
measures = [
    "no_disability_under_18",
    "no_disability_18_64",
    "no_disability_65_plus",
    "any_disability_under_18",
    "any_disability_18_64",
    "any_disability_65_plus",
]

fieldnames = ["county"]

for measure in measures:
    fieldnames.extend([measure, measure + "_rse_flag"])

fieldnames.append("total_population")

# Extract Oregon counties only
records = []

for row in range(9, sheet.max_row + 1):
    county_value = sheet.cell(row, 1).value

    if not county_value:
        continue

    county_value = str(county_value).strip()

    # Exclude Washington and other non-Oregon records
    if not county_value.startswith("OR:"):
        continue

    record = {
        "county": county_value.replace("OR:", "").strip().title()
    }

    for index, measure in enumerate(measures, start=2):
        number, flag = parse_estimate(sheet.cell(row, index).value)
        record[measure] = number
        record[measure + "_rse_flag"] = flag

    record["total_population"] = sheet.cell(row, 8).value
    records.append(record)

workbook.close()

# Save the clean CSV
with output_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print("Extraction complete!")
print("Oregon counties extracted:", len(records))
print("Output file:", output_file)
print("First three records:")

for record in records[:3]:
    print(record)
