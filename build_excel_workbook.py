from pathlib import Path
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "clean_data"
OUTPUTS = ROOT / "outputs"
OUTPUT_FILE = OUTPUTS / "oregon_health_disability_analytics.xlsx"

OUTPUTS.mkdir(exist_ok=True)

# --------------------------------------------------
# LOAD PROJECT DATA
# --------------------------------------------------

population = pd.read_csv(CLEAN / "county_population_2025_2035.csv")
disability = pd.read_csv(CLEAN / "oregon_county_disability_analysis.csv")
integrated = pd.read_csv(CLEAN / "oregon_population_disability_integrated.csv")
residential = pd.read_csv(CLEAN / "oregon_residential_vacancy_clean.csv")
vacancy_county = pd.read_csv(OUTPUTS / "residential_vacancy_by_county.csv")
vacancy_provider = pd.read_csv(OUTPUTS / "residential_vacancy_by_provider_type.csv")

# --------------------------------------------------
# PREPARE ANALYSIS TABLES
# --------------------------------------------------

population["YEAR"] = pd.to_numeric(population["YEAR"])
population["total_population"] = pd.to_numeric(population["total_population"])
population["population_65_plus"] = pd.to_numeric(population["population_65_plus"])
population["population_65_plus_pct"] = pd.to_numeric(
    population["population_65_plus_pct"]
)

pivot = population.pivot(
    index="COUNTY",
    columns="YEAR",
    values="total_population"
).reset_index()

if 2025 not in pivot.columns or 2035 not in pivot.columns:
    raise ValueError("Population data must contain both 2025 and 2035.")

growth = pivot.copy()
growth["population_change"] = growth[2035] - growth[2025]
growth["growth_percentage"] = (
    growth["population_change"] / growth[2025] * 100
)
growth = growth.sort_values("growth_percentage", ascending=False)

age65 = population.pivot(
    index="COUNTY",
    columns="YEAR",
    values=["population_65_plus", "population_65_plus_pct"]
)
age65.columns = [
    f"{metric}_{year}" for metric, year in age65.columns
]
age65 = age65.reset_index()

# --------------------------------------------------
# CREATE WORKBOOK
# --------------------------------------------------

wb = Workbook()
summary = wb.active
summary.title = "Executive Summary"

sheets = {}

def add_dataframe_sheet(name, dataframe):
    ws = wb.create_sheet(name)
    sheets[name] = ws

    for row in dataframe.itertuples(index=False, name=None):
        ws.append(list(row))

    if len(dataframe.columns):
        ws.insert_rows(1)
        for col_num, column_name in enumerate(dataframe.columns, 1):
            ws.cell(row=1, column=col_num, value=str(column_name))

    return ws

# --------------------------------------------------
# EXECUTIVE SUMMARY
# --------------------------------------------------

summary["A1"] = "OREGON HEALTH & DISABILITY DATA ANALYTICS"
summary["A1"].font = Font(size=18, bold=True, color="FFFFFF")
summary["A1"].fill = PatternFill("solid", fgColor="17365D")
summary.merge_cells("A1:F1")
summary["A1"].alignment = Alignment(horizontal="center")

summary["A3"] = "PROJECT OVERVIEW"
summary["A3"].font = Font(size=13, bold=True, color="17365D")

summary_rows = [
    ("Analysis area", "Oregon counties"),
    ("Population forecast period", "2025–2035"),
    ("Population forecast counties", population["COUNTY"].nunique()),
    ("Disability estimate counties", disability["county"].nunique()),
    ("Residential vacancy provider records", len(residential)),
    ("Counties represented in vacancy report", residential["County Name"].nunique()),
    ("Reported residential vacancies", residential["Current Vacancies"].sum()),
    ("Missing vacancy values", residential["Current Vacancies"].isna().sum()),
    ("Residential report update date", "December 11, 2026"),
    ("Project extraction date", "December 16, 2026"),
]

for row in summary_rows:
    summary.append(row)

summary["A16"] = "IMPORTANT DATA LIMITATIONS"
summary["A16"].font = Font(size=13, bold=True, color="17365D")

limitations = [
    "Population forecasts cover 35 counties; disability estimates cover 36 counties.",
    "The residential vacancy report represents 13 counties, not all Oregon counties.",
    "Vacancy figures are provider-reported and are not independently verified for accuracy or completeness.",
    "Missing vacancy values are not treated as zero.",
    "No statewide residential vacancy rate is calculated.",
    "The adult residential vacancy report is kept separate from the Child Foster Home vacancy report.",
]

for item in limitations:
    summary.append([item])

summary.column_dimensions["A"].width = 43
summary.column_dimensions["B"].width = 85
summary.freeze_panes = "A4"

# --------------------------------------------------
# DATA WORKSHEETS
# --------------------------------------------------

add_dataframe_sheet("Population Forecasts", population)
add_dataframe_sheet("Population Growth", growth)
add_dataframe_sheet("Age 65+ Analysis", age65)
add_dataframe_sheet("Disability Estimates", disability)

age_columns = [
    column for column in disability.columns
    if any(term in column.lower() for term in [
        "county", "under_18", "18_64", "65_plus", "share_pct"
    ])
]
add_dataframe_sheet(
    "Disability by Age",
    disability[age_columns]
)

add_dataframe_sheet("Integrated Analysis", integrated)
add_dataframe_sheet("Residential Detail", residential)
add_dataframe_sheet("Vacancy by County", vacancy_county)
add_dataframe_sheet("Vacancy by Provider", vacancy_provider)

# --------------------------------------------------
# SOURCES AND METHODOLOGY
# --------------------------------------------------

sources = wb.create_sheet("Sources & Methodology")

source_rows = [
    ["DATA SOURCES AND METHODOLOGY"],
    ["Population forecasts", "Portland State University Population Research Center."],
    ["Disability estimates", "County-level disability estimates supplied in the project source workbook."],
    ["Residential vacancy", "Oregon Department of Human Services, Office of Developmental Disabilities Services."],
    ["Residential vacancy report", "https://www.oregon.gov/odhs/providers-partners/idd/Pages/vacancy-report.aspx"],
    ["Licensing directory", "https://ltclicensing.oregon.gov/Providers"],
    ["Residential report update", "December 11, 2026"],
    ["Project extraction date", "December 16, 2026"],
    ["Population growth calculation", "(2035 population - 2025 population) / 2025 population × 100."],
    ["Age 65+ analysis", "Population aged 65 and older, including county-level percentages."],
    ["Vacancy data treatment", "Missing vacancy values remain missing and are not replaced with zero."],
    ["Vacancy reporting limitation", "Provider-reported information; accuracy and completeness are not independently verified."],
    ["Geographic limitation", "The residential vacancy report includes 13 counties in this extracted snapshot."],
    ["Scope limitation", "The adult residential vacancy report does not represent every licensed residential care setting in Oregon."],
    ["Separate dataset", "The Child Foster Home vacancy report is a separate dataset and is not combined with adult residential data."],
]

for row in source_rows:
    sources.append(row)

sources.column_dimensions["A"].width = 32
sources.column_dimensions["B"].width = 110
sources.freeze_panes = "A2"

# --------------------------------------------------
# ADD EXISTING CHARTS
# --------------------------------------------------

chart_locations = {
    "Population Growth": [
        ("outputs/county_population_growth_percentage_2025_2035.png", "A40"),
    ],
    "Age 65+ Analysis": [
        ("outputs/county_population_65_plus_percentage_2025_2035.png", "A40"),
    ],
    "Disability by Age": [
        ("outputs/county_disability_share_under_18.png", "A40"),
        ("outputs/county_disability_share_18_64.png", "A70"),
        ("outputs/county_disability_share_65_plus.png", "A100"),
    ],
    "Vacancy by County": [
        ("outputs/residential_vacancies_by_county.png", "H2"),
        ("outputs/residential_providers_by_county.png", "H35"),
    ],
    "Vacancy by Provider": [
        ("outputs/residential_vacancy_data_completeness.png", "H2"),
    ],
}

for sheet_name, chart_list in chart_locations.items():
    ws = wb[sheet_name]

    for image_path, cell in chart_list:
        path = ROOT / image_path
        if path.exists():
            img = Image(str(path))
            img.width = 760
            img.height = 440
            ws.add_image(img, cell)

# --------------------------------------------------
# PROFESSIONAL FORMATTING
# --------------------------------------------------

header_fill = PatternFill("solid", fgColor="17365D")
header_font = Font(color="FFFFFF", bold=True)
thin_gray = Side(style="thin", color="D9E2F3")

for ws in wb.worksheets:
    ws.sheet_view.showGridLines = False

    if ws.max_row >= 1 and ws.title not in [
        "Executive Summary", "Sources & Methodology"
    ]:
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True
            )

        ws.row_dimensions[1].height = 32

        # Set practical column widths
        for column_cells in ws.columns:
            column_letter = get_column_letter(column_cells[0].column)
            values = [
                str(cell.value) for cell in column_cells[:100]
                if cell.value is not None
            ]
            width = max((len(value) for value in values), default=12)
            ws.column_dimensions[column_letter].width = min(
                max(width + 2, 12), 32
            )

        # Readable table borders and alignment
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.border = Border(bottom=thin_gray)
                cell.alignment = Alignment(vertical="center")

        # Format percentage columns
        for column_cells in ws.columns:
            heading = str(column_cells[0].value).lower()
            if "pct" in heading or "percentage" in heading:
                for cell in column_cells[1:]:
                    if isinstance(cell.value, (int, float)):
                        cell.number_format = '0.0"%"'

        # Format numeric population and vacancy fields
        for column_cells in ws.columns:
            heading = str(column_cells[0].value).lower()
            if any(term in heading for term in [
                "population", "vacancies", "capacity", "change"
            ]):
                for cell in column_cells[1:]:
                    if isinstance(cell.value, (int, float)):
                        cell.number_format = "#,##0.0"

# Save workbook
wb.save(OUTPUT_FILE)

# --------------------------------------------------
# VALIDATE SAVED WORKBOOK
# --------------------------------------------------

check = load_workbook(OUTPUT_FILE, read_only=False)

print("\nEXCEL WORKBOOK CREATED SUCCESSFULLY")
print("-----------------------------------")
print("File:", OUTPUT_FILE)
print("Worksheets:", len(check.sheetnames))

for ws in check.worksheets:
    print(f"{ws.title}: {ws.max_row} rows x {ws.max_column} columns")

print("Charts embedded:", sum(len(ws._images) for ws in check.worksheets))
print("File size:", round(OUTPUT_FILE.stat().st_size / 1024 / 1024, 2), "MB")
