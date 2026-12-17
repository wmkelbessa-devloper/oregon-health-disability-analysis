# Oregon Health & Disability Data Analytics
## A County-Level Study of Population Change, Disability, and Residential Service Availability

**Project type:** Public-sector data analytics  
**Geographic focus:** Oregon, United States  
**Tools:** Python, pandas, Excel, openpyxl, Matplotlib, Git, and GitHub  
**Project status:** Core analysis and Excel reporting completed

---

## 1. Executive Summary

This project analyzes Oregon population forecasts, county-level disability estimates, and provider-reported residential vacancy information.

The objective is to organize multiple public datasets into a reproducible analytical workflow and explore demographic patterns that may be relevant to disability-related services, population aging, and residential support planning.

The project combines data extraction, cleaning, validation, exploratory analysis, visualization, documentation, and Excel reporting.

A key part of the work was identifying differences in geographic coverage and documenting limitations rather than making unsupported assumptions.

## 2. Business Problem

Public agencies, service providers, researchers, and community organizations need reliable information to understand changing population characteristics and potential service-planning challenges.

Three questions motivated this analysis:

1. How is Oregon's county population projected to change between 2025 and 2035?
2. How does disability prevalence vary across age groups and counties?
3. What does the available residential vacancy report reveal about reported provider vacancies and geographic coverage?

The analysis provides an organized evidence base for further investigation. It does not attempt to predict future disability-service demand or establish whether reported vacancies are sufficient to meet community needs.

## 3. Data Sources

### Population forecasts
- Organization: Portland State University, Population Research Center.
- Source workbook: `oregon_county_population_forecasts.xlsx`.
- Forecast period used: 2025–2035.
- Geographic coverage: 35 Oregon counties.
- Variables include county, year, total population, and population aged 65 and older.

### Disability estimates
- Organization: Portland State University, Population Research Center.
- Source workbook: `oregon_county_disability_estimates.xlsx`.
- Underlying data: 2024 American Community Survey five-year estimates.
- Geographic coverage: 36 Oregon counties.
- Analysis includes disability estimates across age groups.

### Residential vacancy information
- Organization: Oregon Department of Human Services, Office of Developmental Disabilities Services.
- Source workbook: `oregon_residential_vacancy_report.xlsx`.
- Report update date: December 11, 2026.
- Project extraction date: December 16, 2026.
- Extracted records: 299 providers across 13 counties.

The residential report contains provider-reported information for specified developmental disability residential service settings. It is not a comprehensive listing of all Oregon residential care facilities.

## 4. Tools and Technical Skills

| Tool | Application |
|---|---|
| Python | Data processing and automation |
| pandas | Data extraction, cleaning, aggregation, and analysis |
| openpyxl | Excel workbook creation and formatting |
| Matplotlib | Data visualization |
| Excel | Analytical reporting and presentation |
| Git | Version control |
| GitHub | Project documentation and publication |

## 5. Analytical Methodology

The project followed a reproducible workflow:

1. Inspected original Excel workbooks and worksheets.
2. Extracted relevant population and disability estimates.
3. Cleaned column names, data types, and provider classifications.
4. Validated county coverage, missing values, and duplicate records.
5. Integrated compatible population and disability datasets.
6. Calculated county population growth percentages.
7. Compared population aged 65 and older between 2025 and 2035.
8. Examined disability estimates by age group.
9. Aggregated residential vacancy information by county and provider type.
10. Created visualizations and an Excel reporting workbook.
11. Documented data sources, methodology, and analytical limitations.

## 6. Key Findings

### Population and aging
- The population forecast dataset contains 35 Oregon counties.
- The analysis compares projected population changes between 2025 and 2035.
- County-level visualizations show projected population growth and changes in the share of residents aged 65 and older.
- Population forecasts are not disability forecasts.

### Disability estimates
- Disability estimates were extracted for all 36 Oregon counties.
- Estimates were examined across under-18, ages 18–64, and 65-and-older groups.
- Relative standard error warnings were retained and documented.
- County-level comparisons require consideration of sampling uncertainty.

### Residential vacancy
- The extracted report contains 299 provider records across 13 counties.
- The sum of known reported vacancies is 479.
- Twelve provider records have missing vacancy values.
- Known reported bed capacity totals 968, with seven records missing capacity information.
- Adult 24-Hour Residential, Adult Foster Care, and Supported Living are represented in the extracted data.

These figures describe the extracted report snapshot, not statewide residential capacity or a verified statewide vacancy rate.

## 7. Data Quality and Limitations

Data integrity was a central principle throughout the project.

Important limitations include:

- The population forecast dataset covers 35 counties, while disability estimates cover 36.
- The PSU population forecast workbook excludes Multnomah County.
- The residential vacancy report covers only 13 counties in this extraction.
- Vacancy information is provider-reported and is not independently checked for accuracy or completeness by ODDS/CDDPs.
- Provider updates may be delayed.
- Missing vacancy values are not treated as zero.
- A statewide vacancy rate is not calculated.
- The separate Child Foster Home vacancy report is not combined with adult residential vacancy information.
- ACS estimates are subject to sampling error.
- Population forecasts contain uncertainty.

The analysis does not claim to reproduce PSU's official disability forecasting model or establish future service demand.

## 8. Deliverables

The project includes:

- Python scripts for data inspection, extraction, cleaning, analysis, and visualization.
- Cleaned CSV datasets.
- County-level population and disability visualizations.
- Residential vacancy visualizations.
- Data source documentation.
- Data quality report.
- Excel analytics workbook containing 11 worksheets and 8 embedded charts.

**Excel workbook:** `outputs/oregon_health_disability_analytics.xlsx`

## 9. Business Relevance

The project demonstrates how public datasets can be transformed into structured information for research and planning.

Potential applications include:

- Understanding demographic change.
- Identifying counties with different population-aging patterns.
- Comparing disability estimates across age groups.
- Exploring the geographic distribution of reported residential vacancies.
- Supporting further investigation by public agencies and service organizations.

The results are intended to inform questions and guide additional research, not replace official planning, licensing, or service-capacity assessments.

## 10. Conclusion

This project demonstrates a complete applied data analytics workflow using real public-sector datasets.

It emphasizes reproducibility, data validation, transparent methodology, and responsible interpretation of results.

**Core principle: Data integrity comes before completeness.**

## Project Repository

GitHub: https://github.com/wmkelbessa-devloper/oregon-health-disability-analysis