# Disability Data Extraction and Validation Workflow

## Objective

Extract and validate county-level disability estimates for Oregon using the PSU Population Research Center's 2024 ACS five-year estimates.

## Source Data

- Workbook: `oregon_county_disability_estimates.xlsx`
- Worksheet: `D_A3`
- Header row: Excel row 8
- Data begins: Excel row 9
- Oregon records: 36 counties

## Extraction Process

1. Load the original Excel workbook using openpyxl.
2. Read the `D_A3` worksheet.
3. Extract Oregon records identified by the `OR:` prefix.
4. Exclude non-Oregon records, including Washington's Clark County.
5. Extract disability and no-disability estimates across three age groups.
6. Preserve relative standard error (RSE) warning markers in separate columns.
7. Export the extracted records to `clean_data/oregon_county_disability.csv`.

## Disability Categories

- Under 18
- 18–64
- 65 and older

The source provides both no-disability and any-disability estimates for each age group.

## Validation Process

The validation script checks:

- Expected county count.
- Duplicate county records.
- Missing required estimates.
- Valid population denominators.
- Disability totals and percentages.
- RSE uncertainty markers.
- Reconciliation between age-group estimates and source population totals.

## Verified Quality Results

| Check | Result |
|---|---:|
| Oregon counties | 36 |
| Duplicate counties | 0 |
| Missing required estimates | 0 |
| Exact population matches | 24 |
| Differences of one person | 12 |
| Maximum absolute difference | 1 |

## RSE Uncertainty

Under-18 disability estimates:

- 3 counties with `*` markers.
- 10 counties with `**` markers.
- 23 counties without warning markers.

No RSE warning markers were identified in the other two age groups.

Warning markers are preserved in the cleaned dataset.

## Important Interpretation Limitations

- These are 2024 ACS five-year estimates, not future disability projections.
- Small differences in population reconciliation are documented rather than corrected.
- The disability dataset covers 36 Oregon counties.
- The population forecast dataset used elsewhere in this project covers only 35 counties.

## Reproducibility

Run the extraction:

`python extract_disability.py`

Run the validation:

`python validate_disability.py`

Both commands should be executed from the project root with the project Python environment activated.
