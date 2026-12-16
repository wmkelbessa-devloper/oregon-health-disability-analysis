# Data Sources and References

## 1. Oregon Population Forecasts

**Source organization:** Portland State University (PSU), Population Research Center (PRC)

**Source file:** `oregon_county_population_forecasts.xlsx`

**Worksheet:** `age_specific_combined_results`

**Data used:**
- County-level population forecasts
- Year
- County
- Sex
- Five-year age group
- Population count

**Forecast years used in the current analysis:** 2025 and 2035.

**Coverage limitation:** The supplied PSU county forecast dataset contains 35 counties and does not include Multnomah County. Multnomah County is therefore excluded from the current population analysis.

## 2. Oregon Disability Estimates

**Source organization:** Portland State University (PSU), Population Research Center (PRC)

**Source file:** `oregon_county_disability_estimates.xlsx`

**Worksheet:** `D_A3`

**Data used:**
- County-level disability estimates
- Age groups under 18, 18–64, and 65+
- Any-disability estimates
- No-disability estimates
- Relative standard error (RSE) warning markers

**Reference period:** 2024 American Community Survey (ACS) five-year estimates, as identified in the source workbook.

**Important distinction:** These are estimates based on ACS data, not future disability projections.
**Official REALD data repository:**
https://github.com/PSU-Population-Research-Center/census_reald

**Technical documentation:** The repository provides release
information, data definitions, estimation methodology, and
citation guidance.

**Population universe:** Disability status is assessed for the
civilian noninstitutionalized population. It does not include
institutional group quarters populations.


## 3. Population Forecast Methodology

**Source organization:** Portland State University, Population Research Center

**Reference document:** *Methods and Data for Developing Coordinated Population Forecasts*

**Version referenced:** Updated July 2026.

The methodology reference describes the demographic methods used in developing population forecasts, including births, deaths, and migration.

The project uses this document to explain the context and limitations of the population forecast data. It does not independently reproduce the full PSU forecasting model.

## 4. Multnomah County Data Investigation

**Potential additional source:** Metro (Portland metropolitan planning organization)

The project investigated Metro's county-level population forecast resources because Multnomah County is absent from the PSU county forecast workbook used here.

A request was sent to Metro asking whether compatible 2025 and 2035 population forecasts by five-year age group and sex are available, together with their methodology.

**Status:** Awaiting response.

No missing age-sex population values have been estimated or fabricated.

## 5. Data Integrity and Attribution

- Original source files are retained in `raw_data/`.
- Processed datasets are stored separately in `clean_data/`.
- Source estimates are not silently modified.
- RSE warning markers are preserved and documented.
- Incompatible data sources are not combined without a documented methodological justification.
- All population totals must be interpreted within their documented geographic coverage.

## 6. Official Source Links

1. PSU Population Research Center — Population Forecasts  
   https://www.pdx.edu/population-research/population-forecasts

2. PSU Population Research Center — Oregon REALD County-Level Population Estimates  
   https://www.pdx.edu/population-research/oregon-reald-county-level-population-estimates

3. PSU Population Research Center — Forecast Program Information  
   https://www.pdx.edu/population-research/forecast-program-information

4. PSU Population Research Center — Methods and Data for Developing Coordinated Population Forecasts  
   Refer to the official methodology document used during this project.

## 7. Disability Population Denominator Limitation

PSU's REALD documentation explains that disability status is assessed for the civilian noninstitutionalized population.

Consequently, disability estimates and their associated population denominators must not automatically be interpreted as representing the entire county population.

This project preserves the source worksheet's population field and documents the distinction when interpreting disability estimates.

## 8. Attribution and Responsible Use

The original datasets are attributed to Portland State University Population Research Center and their respective source publications.

Before publishing original source workbooks or derived datasets in a public repository, verify applicable redistribution and attribution requirements.

Until those requirements are confirmed, original source workbooks and derived datasets should remain outside the public GitHub repository.

The project should provide official source links and instructions for obtaining the original datasets.