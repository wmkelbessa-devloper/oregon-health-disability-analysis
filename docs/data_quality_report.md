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