# Data Quality and Validation Report

## 1. Purpose

This report documents the quality checks performed on the Oregon population forecast and disability estimate datasets.

The objective is to make the analytical process transparent, reproducible, and suitable for independent review.

## 2. Population Forecast Dataset

**Source file:** `oregon_county_population_forecasts.xlsx`

**Worksheet:** `age_specific_combined_results`

### Dataset Structure

| Attribute | Result |
|---|---:|
| Original records | 31,500 |
| Counties | 35 |
| Forecast years | 2025–2045 |
| Records per year | 1,260 |
| Records per county per year | 36 |
| Duplicate records identified | 0 |
| Missing values identified | 0 |

### Validation Findings

The original population workbook contains 35 Oregon counties.

Multnomah County is absent from the source workbook, not merely missing from the cleaned output.

The 1,260 annual records are consistent with 35 counties multiplied by 36 sex and age-group combinations per county.

## 3. Disability Estimate Dataset

**Source file:** `oregon_county_disability_estimates.xlsx`

**Primary worksheet:** `D_A3`

**Source basis:** 2024 ACS five-year estimates.

### Validation Findings

| Check | Result |
|---|---:|
| Oregon counties extracted | 36 |
| Duplicate counties | 0 |
| Missing disability estimates | 0 |
| Missing population totals | 0 |
| Under-18 estimates with RSE warnings | 13 |
| One-star warnings | 3 |
| Two-star warnings | 10 |

The other two age groups have no RSE warning markers according to the inspection performed.

### Relative Standard Error Warnings

RSE warning markers are retained because they provide important information about estimate reliability.

The project does not silently remove or modify these markers.

## 4. Population Reconciliation

The disability workbook's population totals were compared with the corresponding population figures.

| Reconciliation result | Counties |
|---|---:|
| Exact matches | 24 |
| Differences of one person | 12 |
| Maximum absolute difference | 1 person |

The original source values were retained.

No figures were adjusted to force exact agreement.

## 5. Geographic Coverage Comparison

| Dataset | Oregon counties |
|---|---:|
| Population forecast dataset | 35 |
| Disability estimate dataset | 36 |

Multnomah County is present in the disability dataset but absent from the PSU age-specific population forecast workbook.

This difference must be resolved or explicitly accounted for before producing complete 36-county comparisons.

## 6. Multnomah County Investigation

The source investigation established:

- PSU's standard age-specific county forecast download contains 35 counties.
- Metro is the designated source for Multnomah County and the Metro Urban Growth Boundary.
- Metro's available distributed forecast includes county-level totals.
- Those totals do not establish a directly compatible age-specific, two-sex dataset.

### Treatment

- Retain the original PSU dataset.
- Do not invent Multnomah age-sex values.
- Keep incompatible sources separate.
- Request compatible data from Metro.
- Document the remaining coverage limitation.

## 7. Important Analytical Limitations

Population forecasts are not disability forecasts.

The current disability dataset is based on 2024 ACS estimates, not official future disability projections.

Population aging may affect future disability-related service needs, but this project must not present population growth alone as a forecast of disability prevalence.

## 8. Quality Assurance Decisions

The following decisions have been made:

1. Original source figures are preserved.
2. No missing county values are invented.
3. RSE warning markers are retained.
4. Small reconciliation differences are documented.
5. County coverage differences are disclosed.
6. Incompatible datasets are not silently combined.
7. Further source investigation is required before completing all-county analysis.

## 9. Current Status

**Validation completed for the inspected source datasets.**

**Full 36-county population analysis remains pending compatible Multnomah County data.**

This report records the validation findings available as of December 16, 2026.


## 10. ODDS Residential Vacancy Dataset

**Source file:** `oregon_residential_vacancy_report.xlsx`

**Worksheet:** `Vacancy Report`

**Report update date:** December 11, 2026.

**Project extraction date:** December 16, 2026.

### Dataset Structure and Validation

| Attribute | Result |
|---|---:|
| Provider records | 299 |
| Counties represented | 13 |
| Provider types | 3 |
| Original columns | 32 |
| Exact duplicate rows | 0 |
| Missing current vacancy values | 12 |
| Missing licensed bed capacity values | 7 |
| Sum of reported vacancies | 479 |
| Sum of reported bed capacity values | 968 |

### Provider Type Validation

| Provider Type | Provider Records | Reported Vacancy Records | Missing Vacancy Records | Reported Vacancies |
|---|---:|---:|---:|---:|
| Adult 24-Hour Residential | 239 | 239 | 0 | 366 |
| Adult Foster Care | 43 | 43 | 0 | 103 |
| Supported Living | 17 | 5 | 12 | 10 |
| **Total** | **299** | **287** | **12** | **479** |

### Geographic Coverage

The report contains provider records from 13 Oregon counties:

Clackamas, Clatsop, Coos, Douglas, Hood River, Lane, Linn, Marion, Multnomah, Polk, Umatilla, Washington, and Yamhill.

Multnomah County has the largest number of provider records in this report, with 155, followed by Clackamas with 65 and Washington with 59.

The report does not contain provider records for all 36 Oregon counties. Its geographic coverage must not be interpreted as a complete statewide inventory.

### Missing Data Assessment

The inspection identified:

- 12 missing current vacancy values.
- All 12 missing vacancy values belong to Supported Living providers.
- 7 missing licensed bed capacity values.
- Missing values were preserved during cleaning.
- Missing vacancy values were not converted to zero.

A missing vacancy value means that a vacancy figure was not reported in the dataset. It does not establish that the provider has no vacancies.

### Data Cleaning and Validation Decisions

1. Provider-type capitalization and spacing were standardized.
2. Vacancy and licensed bed capacity fields were converted to numeric values.
3. Missing numerical values were preserved.
4. A `Vacancy Data Status` field was added to distinguish reported and missing vacancy values.
5. County and provider-type summaries were generated.
6. The cleaned dataset was checked for exact duplicate rows.
7. Original source data were retained separately from processed outputs.

### Important Interpretation Limitations

1. Vacancy information is provider-reported and is not independently checked by ODDS or CDDPs for accuracy or completeness.
2. Provider updates may be delayed. The report is updated twice monthly.
3. ODDS verifies the appropriate current license or certificate of listed providers as of each posting date. This does not independently verify reported vacancy counts.
4. The 479 vacancies represent only the sum of nonmissing provider-reported values.
5. The 968 bed-capacity figure represents only the sum of nonmissing reported capacity values.
6. The vacancy and capacity totals must not be used to calculate a statewide vacancy rate because reporting completeness and geographic coverage are limited.
7. The report covers specified DD residential service populations, not every licensed residential care facility in Oregon.
8. The separate Child Foster Home Vacancy Report was not included in this adult residential analysis.

### Processed Outputs

| File | Purpose |
|---|---|
| `clean_data/oregon_residential_vacancy_clean.csv` | Cleaned provider-level dataset |
| `outputs/residential_vacancy_by_county.csv` | County-level vacancy summary |
| `outputs/residential_vacancy_by_provider_type.csv` | Provider-type vacancy summary |

### Current Validation Status

**Residential vacancy cleaning and initial validation completed.**

The dataset is suitable for descriptive analysis of the reported providers and vacancies, provided its missing values, limited coverage, and provider-reported status remain clearly disclosed.
