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


## 9. Oregon ODDS Residential Vacancy Report

**Source organization:** Oregon Department of Human Services (ODHS), Office of Developmental Disabilities Services (ODDS).

**Official source page:**  
https://www.oregon.gov/odhs/providers-partners/idd/Pages/vacancy-report.aspx

**Source file:** `oregon_residential_vacancy_report.xlsx`

**Project file:** `raw_data/oregon_residential_vacancy_report.xlsx`

**Worksheet:** `Vacancy Report`

**Report update date:** December 11, 2026 (shown in the workbook as `12.11.26`).

**Project extraction date:** December 16, 2026.

**Data used:**
- Provider name and provider type
- County and site location
- Current vacancies reported by providers
- Licensed bed capacity
- Accessibility and service characteristics
- Provider-reported expertise and placement-readiness information

**Report coverage:** The report is intended to help people identify licensed DD Adult Foster Homes, licensed DD Group Homes, and certified DD Supported Living Programs. It is not a complete inventory of all residential, assisted-living, nursing, or other care facilities in Oregon.

**Cleaning and processing:**
- Standardized provider-type labels.
- Converted vacancy and bed-capacity fields to numeric values.
- Preserved missing values rather than replacing them with zero.
- Created a vacancy-data-status indicator.
- Produced county-level and provider-type summaries.

**Current analysis coverage:**
- 299 provider records.
- 13 counties represented.
- 479 reported vacancies among records with reported vacancy values.
- 12 records have missing vacancy information.
- 7 records have missing licensed bed-capacity information.
- No exact duplicate rows were identified.

**Important data-quality and interpretation limitations:**

1. Vacancy information is provider-reported and is not independently checked by ODDS or CDDPs for accuracy or completeness.
2. Provider updates may be delayed. The report is updated twice monthly.
3. ODDS verifies that listed providers have an appropriate current license or certificate for authorized services as of each posting date. This does not independently verify vacancy counts.
4. Missing vacancy values must not be interpreted as zero vacancies. In this dataset, all 12 missing vacancy values belong to Supported Living providers.
5. The 479 vacancies represent the sum of reported values only, not a verified statewide vacancy total.
6. The 13 counties represented in this report do not constitute statewide geographic coverage.
7. A statewide vacancy rate must not be calculated by dividing reported vacancies by the reported bed capacity or by all licensed beds. The report's coverage and reporting completeness do not establish a consistent statewide denominator.

**Separate Child Foster Home source:**

ODHS publishes a separate Child Foster Home (CFH) Vacancy Report:

https://www.oregon.gov/odhs/providers-partners/idd/Documents/cfh-public-vacancy-report.xlsx

CFH data represent a different service population and must be analyzed separately from adult residential vacancy data. The CFH report has not been included in the current adult residential vacancy analysis.

**Processed project outputs:**
- `clean_data/oregon_residential_vacancy_clean.csv`
- `outputs/residential_vacancy_by_county.csv`
- `outputs/residential_vacancy_by_provider_type.csv`

**Responsible interpretation:** These data provide a snapshot of provider-reported vacancies in the reporting population. They should be used to describe reported availability, not to estimate total statewide residential capacity or unmet service demand.
