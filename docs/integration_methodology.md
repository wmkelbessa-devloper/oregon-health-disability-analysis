# Population and Disability Data Integration Methodology

## 1. Purpose

This workflow integrates county-level population forecasts with county-level disability estimates to create a combined analytical dataset for Oregon.

The integrated dataset supports analysis of population characteristics alongside available disability estimates while preserving the original source periods and geographic limitations.

## 2. Data Sources

### Population Forecast Data

- Source: Portland State University Population Research Center (PSU PRC)
- Input file: `county_population_2025_2035.csv`
- Forecast years: 2025 and 2035
- Geographic coverage: 35 Oregon counties
- Key measures:
  - Total projected population
  - Population aged 65 and older
  - Percentage of population aged 65 and older

### Disability Estimate Data

- Source: PSU Population Research Center
- Input file: `oregon_county_disability.csv`
- Reference period: 2024 ACS five-year estimates
- Geographic coverage: 36 Oregon counties
- Key measures:
  - Disability estimates for ages under 18
  - Disability estimates for ages 18–64
  - Disability estimates for ages 65 and older
  - Corresponding estimates for people without disabilities
  - Relative standard error (RSE) warning flags

The disability estimates represent the civilian noninstitutionalized population and are not future projections.

## 3. Geographic Compatibility

The population forecast dataset contains 35 counties, while the disability dataset contains 36 counties.

The two datasets share 35 counties.

Multnomah County is present in the disability dataset but absent from the PSU population forecast dataset used in this analysis.

To maintain consistent geographic coverage, the integration retains only the 35 matching counties.

Multnomah County is excluded from the integrated dataset rather than assigned an unsupported population forecast.

## 4. Integration Procedure

The Python script `integrate_population_disability.py` performs the following operations:

1. Loads the cleaned population and disability datasets.
2. Standardizes county names by removing leading and trailing whitespace.
3. Identifies matching and unmatched counties.
4. Checks for missing county names.
5. Checks for duplicate county/year population records.
6. Checks for duplicate disability county records.
7. Filters both datasets to the 35 matching counties.
8. Merges the datasets using county names.
9. Sorts the resulting dataset by county and year.
10. Validates the final record count and uniqueness.
11. Exports the integrated dataset as a CSV file.

The merge uses a many-to-one relationship because each county has two population forecast records but one disability estimate record.

## 5. Population Total Naming

Two different population totals are retained under distinct column names:

- `forecast_total_population`: projected county population for 2025 or 2035.
- `disability_source_total_2024`: source-reported 2024 population total associated with the disability estimates.

These measures have different reference periods and population universes. They must not be treated as interchangeable denominators.

## 6. Reference Period and Interpretation

The population forecast data represents future years 2025 and 2035.

The disability estimates represent the 2024 ACS five-year reference period.

During integration, the same 2024 disability estimates are attached to both forecast-year records for each county.

This is a data-linking procedure, not a disability forecasting model.

The repeated disability estimates must not be interpreted as projected disability counts or rates for 2025 or 2035.

Any future analysis must clearly distinguish the historical disability estimates from the projected population measures.

## 7. Validation Results

The integration completed successfully with the following results:

| Validation measure | Result |
|---|---:|
| Population counties | 35 |
| Disability counties | 36 |
| Matching counties | 35 |
| Disability-only counties | 1 |
| Integrated counties | 35 |
| Forecast years | 2025, 2035 |
| Expected records | 70 |
| Actual records | 70 |
| Duplicate county/year records | 0 |

The unmatched county is Multnomah.

The output contains 17 columns, including population forecasts, age-related measures, disability estimates, RSE flags, and the 2024 disability source total.

## 8. Output

The integration script generates:

`clean_data/oregon_population_disability_integrated.csv`

The output contains 70 records representing 35 counties across two forecast years.

The raw source workbooks and cleaned datasets remain outside the public GitHub repository pending confirmation of applicable redistribution permissions.

## 9. Limitations

- Multnomah County is excluded because a compatible population forecast was not available in the selected PSU dataset.
- Disability estimates are based on 2024 ACS five-year data, not 2025 or 2035 projections.
- Disability estimates describe the civilian noninstitutionalized population.
- Relative standard error flags are retained to preserve source quality information.
- The integration does not independently estimate future disability prevalence.
- Population forecasts and ACS estimates have different reference periods and population universes.

## 10. Reproducibility

From the project root, activate the project virtual environment and run:

```bash
python integrate_population_disability.py
```

The script validates geographic compatibility, checks data integrity, performs the integration, and writes the output CSV.