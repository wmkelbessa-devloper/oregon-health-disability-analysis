# Oregon Health & Disability Data Analysis

**A county-level population and disability data research project focused on Oregon.**

## Project Overview

This project examines Oregon population forecasts and county-level disability estimates to understand demographic change and potential future disability-related service needs.

The primary analysis year is **2035**, with 2025 used as the baseline.

The project uses Python and pandas to inspect, extract, clean, validate, and analyze public demographic data.

## Research Objectives

1. Examine county-level population forecasts.
2. Understand disability estimates by age group.
3. Evaluate population aging and potential service needs.
4. Validate source data and document data-quality issues.
5. Identify limitations affecting county comparisons.
6. Build a reproducible analytical workflow.

## Data Sources

### Population Forecasts

- Source: Portland State University (PSU), Population Research Center.
- File: `oregon_county_population_forecasts.xlsx`
- Worksheet: `age_specific_combined_results`
- Forecast period: 2025–2045.
- Geographic coverage: 35 Oregon counties.
- Variables: year, county, sex, five-year age group, population, and source.

### Disability Estimates

- Source: PSU Population Research Center.
- File: `oregon_county_disability_estimates.xlsx`
- Worksheet: `D_A3`
- Based on 2024 American Community Survey (ACS) five-year data.
- Geographic coverage: 36 Oregon counties.
- Variables include disability estimates across three age groups.

## Data Quality and Validation

### Population Dataset

- 31,500 original records.
- 35 counties.
- 1,260 records per year.
- 36 records per county per year.
- No duplicate records identified.
- No missing values identified in the validated dataset.
- Forecast years: 2025–2045.

### Disability Dataset

- 36 Oregon counties extracted.
- No duplicate counties identified.
- No missing disability estimates identified.
- 13 under-18 estimates carry relative standard error warnings.
- 24 counties match population totals exactly.
- 12 counties differ by one person.
- Original estimates and warning markers were retained.

## Multnomah County: Geographic Limitation

The PSU age-specific population forecast workbook contains 35 Oregon counties and excludes Multnomah County.

Multnomah County forecasts are handled separately through Metro.

Available Metro county-level forecast totals do not establish a directly compatible age-specific, two-sex dataset.

Our decisions:

- Do not invent missing population figures.
- Do not estimate missing age-sex groups without a documented method.
- Keep incompatible datasets separate.
- Request compatible data from Metro.
- Document the geographic coverage limitation.

The complete 36-county population analysis remains pending compatible Multnomah data.


## Methodology

PSU's methodology describes:

- The Cohort Component Method for county population forecasts.
- The Housing Unit Method for sub-area forecasts.
- Population changes through births, deaths, and net migration.
- Disability estimates and forecasts informed by demographic and geographic characteristics.
- The assumption that disability rates remain relatively stable within demographic and geographic groups.

This project documents PSU's methodology but does not claim to reproduce its official disability forecasting model.


## Population Visualization Results

The project includes two county-level visualizations using PSU population forecasts for 2025 and 2035.

### 1. County Population Growth (2025–2035)

Shows the projected percentage change in total population for each of the 35 counties included in the PSU dataset.

![County Population Growth 2025–2035](outputs/county_population_growth_percentage_2025_2035.png)

### 2. Population Aged 65+ (2025 vs. 2035)

Compares the percentage of each county's population aged 65 or older in 2025 and 2035.

![County Population Aged 65+](outputs/county_population_65_plus_percentage_2025_2035.png)

### Interpretation and Geographic Coverage

- Both visualizations include 35 counties.
- Multnomah County is excluded because compatible age-specific forecast data has not yet been obtained.
- Population growth represents projected percentage change over the ten-year period, not annual growth.
- The 65+ percentage represents the share of each county's total population aged 65 or older.
- These are population projections, not disability projections.


## Analytical Limitations

- ACS estimates are subject to sampling error.
- Relative standard error warnings must be considered.
- Long-term forecasts contain uncertainty.
- Small populations can be harder to forecast accurately.
- The cited methodology does not explicitly incorporate future climate change impacts.
- Population forecasts are not disability forecasts.
- Current disability estimates must not be presented as official future disability projections.
- County coverage must be checked before combining datasets.
Enumerating objects: 6, done.
Counting objects: 100% (6/6), done.
Delta compression using up to 10 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (4/4), 2.13 KiB | 2.13 MiB/s, done.
Total 4 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/wmkelbessa-devloper/oregon-health-disability-analysis.git
   64907b8..e05e4ef  main -> main

## Technology

- Python
- pandas
- Excel
- CSV
- Git and GitHub
- Tableau (planned)

## Project Status

**In progress**

Completed:
- Original workbooks inspected.
- Population data extracted and validated.
- Disability estimates extracted and validated.
- County coverage mismatch identified.
- PSU methodology reviewed.
- Multnomah County source investigation documented.

Pending:
- Compatible Multnomah County age-specific population data.
- Complete 36-county population analysis.
- Integrated population and disability analysis.
- Additional visualizations.
- Final research report.

## Research Principle

**Data integrity comes before completeness.**

No missing county values are invented, no original estimates are silently adjusted, and methodological limitations are documented transparently.