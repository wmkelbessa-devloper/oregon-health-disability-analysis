# Data Dictionary

## 1. Purpose

This document describes the fields, structure, definitions, and interpretation rules for the Oregon Health & Disability Data Analysis project.

It documents the original population forecast dataset, the disability estimate dataset, and the cleaned datasets produced during analysis.

The purpose is to make the analysis transparent, reproducible, and understandable to other analysts and reviewers.

## 2. Population Forecast Dataset

**Source file:** `raw_data/oregon_county_population_forecasts.xlsx`

**Worksheet:** `age_specific_combined_results`

### Source Fields

| Field | Description |
|---|---|
| YEAR | Population estimate or forecast year. |
| COUNTY | Oregon county name. |
| SEX | Sex category recorded in the source. |
| AGE5 | Five-year age group. |
| POPULATION | Population count for the corresponding county, year, sex, and age group. |
| SOURCE | Source classification supplied in the original workbook. |

### Dataset Coverage

- Forecast period: 2025–2045.
- Counties: 35.
- Sex categories: Female and Male.
- Age groups: 18 five-year age groups.
- Records per county per year: 36.
- Source: Oregon Population Research Center (PSU).

**Geographic limitation:** The standard PSU forecast workbook does not contain Multnomah County. A separate compatible source is being investigated for that county. Multnomah County must not be assigned estimated age-sex forecast values without an appropriate source.

### Cleaned Population Dataset

**File:** `clean_data/county_population_2025_2035.csv`

| Field | Description |
|---|---|
| YEAR | Analysis year (2025 or 2035). |
| COUNTY | County name. |
| total_population | Total population for the county and year, based on the included forecast dataset. |
| population_65_plus | Population aged 65 and older. |
| population_65_plus_pct | Percentage of total population aged 65 and older. |

These descriptions reflect the cleaned dataset's observed column names.

**Important:** Population summaries produced from this dataset cover the 35 counties included in the source workbook, not all 36 Oregon counties.

## 3. Disability Estimate Dataset

**Source file:** `raw_data/oregon_county_disability_estimates.xlsx`

**Worksheet:** `D_A3`

**Source title:** County-level Population Estimates by REALD (2024 definitions).

**Source reference period:** 2024 ACS five-year estimates.

**Source organization:** Population Research Center, Portland State University (PSU).

### Source Fields

The worksheet reports county-level population estimates by disability status and three age groups.

| Source column | Description |
|---|---|
| County | County identifier in the original workbook. |
| Age <18 | Population under 18 with no disability. |
| Age 18-64 | Population aged 18–64 with no disability. |
| Age 65+ | Population aged 65 and older with no disability. |
| Age <18.1 | Population under 18 with any disability. |
| Age 18-64.1 | Population aged 18–64 with any disability. |
| Age 65+.1 | Population aged 65 and older with any disability. |
| Total | Total population represented in the source table. |

**Important column-name clarification:**

The `.1` suffixes are pandas-generated column-name disambiguators. They result from repeated age-group headings in the original worksheet. They do not represent additional age categories.

The first three age-group columns represent the population with no disability. The next three represent the population with any disability.

### Relative Standard Error (RSE) Flags

The original workbook documents the following warning markers:

- `*` — Relative Standard Error (RSE) between 0.3 and 0.5.
- `**` — Relative Standard Error (RSE) greater than 0.5.

The source workbook states that these values are not suppressed.

These markers indicate uncertainty in the estimates. They should be preserved and considered when interpreting or comparing county-level estimates.

## 4. Cleaned Disability Dataset

**File:** `clean_data/oregon_county_disability.csv`

This dataset is derived from the original PSU disability estimate workbook.

The extraction process:

- Retains Oregon county records.
- Excludes non-Oregon geographic records.
- Separates disability estimates from no-disability estimates.
- Preserves the original estimate values.
- Extracts RSE warning markers into separate flag fields.
- Retains the source-reported total population.

The cleaned dataset contains 36 Oregon counties.

### Key Fields

| Field | Description |
|---|---|
| county | Oregon county name. |
| any_disability_under_18 | Estimated population under 18 with any disability. |
| any_disability_18_64 | Estimated population aged 18–64 with any disability. |
| any_disability_65_plus | Estimated population aged 65 and older with any disability. |
| total_population | Total population reported in the original source worksheet. |
| any_disability_under_18_rse_flag | RSE warning marker for the under-18 disability estimate. |
| any_disability_18_64_rse_flag | RSE warning marker for the ages 18–64 disability estimate. |
| any_disability_65_plus_rse_flag | RSE warning marker for the age 65+ disability estimate. |

The cleaned CSV also retains the corresponding no-disability estimates and their source fields where extracted. Refer to the actual CSV for the complete column list.

### Derived Disability Metric

**Metric:** `disability_share_noninstitutionalized_pct`

- **Definition:** Estimated percentage of the source-defined non-institutionalized population with any disability.
- **Numerator:** Sum of the three age-group estimates for people with any disability (under 18, ages 18–64, and ages 65+).
- **Denominator:** The source workbook's reported `Total` column, retained as `total_population` in the cleaned dataset.
- **Formula:** `(disability_total / total_population) * 100`
- **Reference period:** 2024 ACS five-year estimates.
- **Population universe:** Non-institutionalized population, as described in PSU's REALD documentation.
- **Important limitation:** This percentage does not represent the disability share of the entire county population. Do not directly compare its denominator with the separate full-population age-sex forecast dataset.
- **Uncertainty:** Preserve and disclose the source's RSE flags, particularly for estimates with elevated uncertainty.

This is a derived analytical metric calculated during validation and analysis. It is not an original source workbook column.

## 5. Data Quality and Validation Rules

The project includes validation checks to assess completeness, consistency, geographic coverage, and source-data reliability.

The disability dataset validation checks include:

1. Expected geographic coverage of 36 Oregon counties.
2. Duplicate county records.
3. Missing required disability estimates and population totals.
4. Positive population denominators.
5. Presence and preservation of RSE flag fields.
6. Reconciliation between the source-reported total and the sum of the six age-group estimates.

### Population Reconciliation

The sum of the six age-group estimates may differ slightly from the source-reported `Total` column because of rounding.

The validation found:

- 24 counties with exact matches.
- 12 counties with a difference of one person.
- Maximum absolute difference: one person.

Original source totals are retained. No values are silently adjusted to force reconciliation.

### Estimate Uncertainty

The 2024 ACS five-year disability estimates contain elevated RSE warnings in some under-18 county estimates.

In the validation results:

- 13 counties had an under-18 estimate marked with an RSE warning.
- 3 counties had a `*` marker.
- 10 counties had a `**` marker.
- No RSE warning markers were identified in the ages 18–64 or ages 65+ disability estimates.

These estimates should be interpreted with appropriate caution, especially when comparing smaller counties.

## 6. Important Interpretation Rules

1. Population forecasts and disability estimates are different measures.
2. Disability estimates represent 2024 ACS five-year estimates, not future disability projections.
3. Population forecasts cover 2025–2045.
4. The population forecast dataset contains 35 counties, while the disability dataset contains 36 counties.
5. The disability dataset's reported total represents the source-defined population universe, not automatically the entire county population.
6. Preserve original source estimates and RSE flags.
7. Do not interpret population growth as an official forecast of future disability prevalence.
8. Do not combine the two datasets into a single comparison without first reconciling geographic coverage, population universe, age groups, and reference periods.
9. Clearly identify derived metrics and their formulas so that results can be independently reproduced.

## 7. Geographic Coverage and Multnomah County

The population forecast dataset contains 35 Oregon counties and excludes Multnomah County.

The disability estimate dataset contains 36 Oregon counties, including Multnomah County.

A separate compatible population forecast source is being investigated for Multnomah County.

Until compatible age- and sex-specific forecast data are obtained and validated, Multnomah County must remain excluded from the 35-county PSU population forecast analysis.

No missing forecast values should be invented or inferred without a documented, defensible methodology.

## 8. Source and Attribution

The primary data sources are:

- Portland State University (PSU), Population Research Center — Oregon County Population Forecasts.
- Portland State University (PSU), Population Research Center — Oregon REALD County-Level Population Estimates.

Refer to `docs/sources.md` for source links, attribution details, and data reuse considerations.

Refer to `docs/methodology.md`, `docs/data_quality_report.md`, and `docs/analysis_workflow.md` for additional information about the analytical methods, quality checks, and reproducibility procedures.