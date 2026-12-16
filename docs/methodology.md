# Research Methodology

## 1. Purpose

This document describes the data sources, analytical methods, validation procedures, and methodological limitations used in the Oregon Health & Disability Data Analysis project.

The project investigates county-level population change and disability estimates to understand demographic patterns relevant to future health and disability service planning.

## 2. Population Data

**Source:** Portland State University (PSU), Population Research Center.

**Original workbook:** `raw_data/oregon_county_population_forecasts.xlsx`

**Worksheet:** `age_specific_combined_results`

The dataset contains population records by:

- Year
- County
- Sex
- Five-year age group
- Population
- Source

The forecast period is 2025–2045. The project uses 2025 as the baseline and 2035 as its primary analysis year.

### 2.1 PSU Population Forecast Methodology

According to PSU's July 2026 methodology document, county-level forecasts use the Cohort Component Method.

The method accounts for:

- Births
- Deaths
- Net migration

PSU uses the Housing Unit Method for sub-area forecasts.

These are descriptions of the source methodology, not claims that this project independently recreated PSU's forecasting model.

## 3. Disability Data

**Source:** Portland State University, Population Research Center.

**Original workbook:** `raw_data/oregon_county_disability_estimates.xlsx`

**Worksheet:** `D_A3`

The disability dataset is based on 2024 American Community Survey five-year data and includes estimates for three age groups:

- Under 18
- Ages 18–64
- Ages 65 and older

The workbook contains 36 Oregon counties.

### 3.1 Disability Estimation Context

PSU's methodology describes disability forecasting based on demographic and geographic characteristics.

The methodology discusses three combined disability groups:

1. Hearing and vision.
2. Self-care and ambulatory.
3. Cognitive and independent living.

The project uses the available `D_A3` aggregate age-group estimates. It does not claim that these aggregate estimates independently reproduce PSU's complete disability forecasting model.

## 4. Data Processing

Python and pandas are used for:

1. Workbook inspection.
2. Worksheet identification.
3. Header and column inspection.
4. Data extraction.
5. Data cleaning and transformation.
6. County-level reconciliation.
7. Validation of records and missing values.
8. Preparation of analysis-ready CSV files.

Original source workbooks are retained separately from cleaned datasets.

## 5. Data Quality Procedures

The project evaluates:

- Duplicate records.
- Missing values.
- County coverage.
- Year coverage.
- Record counts.
- Population reconciliation.
- Relative standard error (RSE) warning markers.

Original estimates are retained. Differences are documented rather than silently adjusted.

## 6. County Coverage and Multnomah County

The PSU age-specific population forecast workbook contains 35 Oregon counties and excludes Multnomah County.

Multnomah County forecasts are handled separately through Metro.

Available Metro county-level forecast totals do not establish a directly compatible age-specific, two-sex dataset.

The project therefore:

- Retains the original PSU population dataset.
- Does not invent missing Multnomah values.
- Does not estimate missing age-sex records without a documented method.
- Keeps incompatible sources separate.
- Requests compatible data from Metro.

A complete 36-county population analysis remains pending.

## 7. Analytical Assumptions

PSU's methodology assumes disability rates remain relatively stable within demographic and geographic groups when applying rates to forecast populations.

Population aging can increase the number of people with disabilities even when rates remain stable.

This is an explanation of the source methodology, not an independently validated assumption adopted as a prediction by this project.

## 8. Limitations

- ACS estimates contain sampling error.
- RSE warnings affect the interpretation of some estimates.
- Long-term population forecasts are uncertain.
- Small populations are more difficult to forecast accurately.
- The cited PSU methodology does not explicitly incorporate future climate change impacts.
- The current population dataset excludes Multnomah County.
- The disability estimates are not official future disability projections.

**Population forecasts must not be presented as disability forecasts.**

## 9. Research Integrity

The project follows these principles:

- Preserve original source data.
- Maintain transparent processing steps.
- Never invent missing values.
- Avoid unsupported assumptions.
- Clearly distinguish estimates from forecasts.
- Document geographic coverage differences.
- Make analytical limitations visible to readers.

## 10. Primary Methodology Reference

Portland State University, Population Research Center.

*Methods and Data for Developing Coordinated Population Forecasts.*

Updated July 2026.

Refer to the project's source register for source links and additional documentation.