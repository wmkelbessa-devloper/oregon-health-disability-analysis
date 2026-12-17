# Oregon Health & Disability Data Analytics

**A real-world data analytics project exploring population growth, disability estimates, population aging, and residential service availability across Oregon counties.**

[![Python](https://img.shields.io/badge/Python-3.12+-blue)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Data%20Analysis-Pandas-150458)](https://pandas.pydata.org/)
[![Excel](https://img.shields.io/badge/Reporting-Excel-green)](https://www.microsoft.com/excel)
[![Status](https://img.shields.io/badge/Status-Analysis%20Completed-success)]()

---

## Project Overview

This project transforms multiple Oregon public-sector datasets into an organized analytical resource.

It examines:

- County-level population forecasts from 2025 to 2035.
- Disability estimates across three age groups.
- Population aging and county-level demographic change.
- Provider-reported developmental disability residential vacancies.

The project demonstrates a complete data analytics workflow, including data extraction, cleaning, validation, integration, visualization, documentation, and Excel reporting.

## Key Findings

| Analysis | Finding |
|---|---:|
| Population forecast counties | 35 |
| Disability estimate counties | 36 |
| Residential provider records | 299 |
| Counties represented in residential vacancy report | 13 |
| Known reported residential vacancies | 479 |
| Missing residential vacancy values | 12 |
| Excel workbook worksheets | 11 |
| Embedded workbook charts | 8 |

**Important:** Residential vacancy figures are provider-reported. They do not represent a verified statewide vacancy total or vacancy rate.

## Visualizations

### 1. County Population Growth (2025–2035)

Projected percentage change in total population across the 35 counties in the PSU forecast dataset.

![County Population Growth](outputs/county_population_growth_percentage_2025_2035.png)

### 2. Population Aged 65+ (2025 vs. 2035)

Compares the projected percentage of each county's population aged 65 and older.

![Population Aged 65+](outputs/county_population_65_plus_percentage_2025_2035.png)

### 3. Disability Estimates by Age Group

County-level comparisons of disability estimates.

**Under age 18**

![Disability under 18](outputs/county_disability_share_under_18.png)

**Ages 18–64**

![Disability ages 18 to 64](outputs/county_disability_share_18_64.png)

**Ages 65 and older**

![Disability ages 65 plus](outputs/county_disability_share_65_plus.png)

### 4. Residential Vacancy Analysis

Reported residential vacancies by county.

![Residential vacancies by county](outputs/residential_vacancies_by_county.png)

Provider distribution by county.

![Residential providers by county](outputs/residential_providers_by_county.png)

Residential vacancy data completeness by provider type.

![Residential vacancy data completeness](outputs/residential_vacancy_data_completeness.png)

## Excel Analytics Workbook

The project includes a professionally formatted Excel workbook with 11 worksheets and 8 embedded charts.

**[Open the Excel workbook](outputs/oregon_health_disability_analytics.xlsx)**

Worksheets include:

1. Executive Summary
2. Population Forecasts
3. Population Growth
4. Age 65+ Analysis
5. Disability Estimates
6. Disability by Age
7. Integrated Analysis
8. Residential Detail
9. Vacancy by County
10. Vacancy by Provider
11. Sources & Methodology

## Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| pandas | Data cleaning and analysis |
| openpyxl | Excel workbook generation |
| Matplotlib | Data visualization |
| Excel | Reporting and presentation |
| CSV | Structured data storage |
| Git | Version control |
| GitHub | Project publication |

## Data Sources

- **Population forecasts:** Portland State University, Population Research Center.
- **Disability estimates:** PSU county-level estimates based on 2024 American Community Survey five-year data.
- **Residential vacancy:** Oregon Department of Human Services, Office of Developmental Disabilities Services.

Official residential vacancy information: [ODHS Residential Vacancy Report](https://www.oregon.gov/odhs/providers-partners/idd/Pages/vacancy-report.aspx).

## Data Quality and Limitations

Data integrity is a central principle of this project.

- Population forecasts cover 35 counties; disability estimates cover 36 counties.
- Multnomah County is excluded from the PSU age-specific population forecast dataset used here.
- Residential vacancy data covers only 13 counties in the extracted report.
- Twelve residential provider records have missing vacancy values.
- Missing values are not replaced with zero.
- Vacancy information is provider-reported and is not independently verified for accuracy or completeness.
- A statewide residential vacancy rate is not calculated.
- Child Foster Home vacancy information is maintained separately from adult residential vacancy analysis.
- ACS estimates and long-term population forecasts contain uncertainty.

## Project Documentation

- [Full Project Case Study](docs/case_study.md)
- [Data Sources and References](docs/sources.md)
- [Data Quality Report](docs/data_quality_report.md)

## Repository Structure

```text
Oregon_Health_Disability_Project/
│
├── raw_data/
├── clean_data/
├── outputs/
├── docs/
│   ├── case_study.md
│   ├── sources.md
│   └── data_quality_report.md
│
├── analyze_population.py
├── analyze_disability_opportunity.py
├── integrate_population_disability.py
├── clean_residential_vacancy.py
├── visualize_population.py
├── visualize_disability.py
├── visualize_residential_vacancy.py
├── build_excel_workbook.py
│
├── requirements.txt
└── README.md
```

## Project Status

**Core data analysis and Excel reporting completed.**

The project provides a reproducible analytical workflow and documents remaining geographic coverage limitations.

Future improvements may include obtaining compatible Multnomah County population forecasts, extending geographic coverage, and developing an interactive Tableau dashboard.

---

**Research principle: Data integrity comes before completeness.**