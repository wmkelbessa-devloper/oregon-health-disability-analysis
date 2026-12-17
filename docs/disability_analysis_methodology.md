# Disability Analysis Methodology

## 1. Purpose

This analysis examines county-level disability estimates across Oregon to identify geographic and age-related patterns that can inform further research into residential care services.

The intended audience includes prospective adult foster home operators, group home providers, IDD residential service providers, existing providers, and community organizations.

The analysis is an initial needs-assessment component. It does not independently establish unmet residential care demand or business viability.

## 2. Data Source

**Source organization:** Portland State University Population Research Center (PSU PRC)

**Source dataset:** County-level Population Estimates by REALD (2024 definitions)

**Original source:** 2024 American Community Survey (ACS) five-year estimates

**Source population universe:** Civilian noninstitutionalized population.

The dataset covers 36 Oregon counties.

## 3. Age Groups

The analysis examines three age groups:

- Under 18
- Ages 18–64
- Ages 65 and older

For each age group, the source provides estimates for people with and without disabilities.

## 4. Disability Share Calculations

Disability share is calculated separately for each age group.

**Formula:**

Disability Share (%) = (Population with a disability / Total population in the age group) × 100

The age-group denominator is calculated by adding the population with a disability to the population without a disability.

### Overall Disability Share

The overall disability share combines the three age groups.

**Formula:**

Overall Disability Share (%) = (Total population with a disability across all three age groups / Total population represented across all three age groups) × 100

This is a population-weighted calculation, not an average of the three age-group percentages.

## 5. Data Validation

The analysis performs the following checks:

- Confirms that all required columns exist.
- Checks for missing county names.
- Checks for duplicate county records.
- Confirms that age-group denominators are positive and complete.
- Calculates age-specific disability shares.
- Calculates overall disability shares.
- Compares summed age-group estimates with the source-reported population total.
- Preserves all original relative standard error (RSE) flags.

The dataset contains 36 counties.

The maximum absolute difference between the summed age-group estimates and the source-reported population total is one person.

## 6. Statistical Reliability

The source includes RSE warning flags.

- `*`: Relative standard error between 0.3 and 0.5.
- `**`: Relative standard error greater than 0.5.

For under-18 disability estimates, 13 counties have RSE flags:

- 3 estimates have `*`.
- 10 estimates have `**`.

No RSE flags were identified for the 18–64 or 65+ disability estimates in this dataset.

These flags are retained in the analytical output. County rankings are descriptive point-estimate rankings and are not adjusted for statistical uncertainty.

## 7. Residential Care Interpretation

Disability prevalence is a useful starting point for understanding geographic and demographic patterns.

However, a disability estimate does not establish that an individual needs or wants residential care.

The dataset is not specific to intellectual and developmental disabilities (IDD), adult foster home eligibility, or group home eligibility.

The analysis must therefore be combined with additional information, including:

- IDD-specific population estimates.
- Existing residential providers and licensed capacity.
- Current placements and available waitlist information, where accessible.
- Geographic distribution and accessibility of services.
- Workforce availability.
- Licensing and regulatory requirements.
- Reimbursement and operating costs.

Adult foster homes, group homes, and IDD residential services must be evaluated as distinct service models.

## 8. Important Limitations

1. The disability estimates are based on 2024 ACS five-year estimates, not 2025 or 2035 disability projections.
2. The source population universe is the civilian noninstitutionalized population and excludes institutional group quarters.
3. Some estimates have substantial relative sampling error.
4. Small county populations can produce unstable percentages and rankings.
5. General disability estimates do not identify the number of people requiring residential care.
6. The analysis does not measure provider capacity, unmet demand, waitlists, or market viability.
7. The analysis does not independently estimate IDD-specific residential service needs.

## 9. Output

**Input file:**

`clean_data/oregon_county_disability.csv`

**Analytical output:**

`clean_data/oregon_county_disability_analysis.csv`

**Analysis script:**

`analyze_disability_opportunity.py`

The analytical CSV retains the original source estimates and RSE flags and adds calculated age-group and overall disability measures.

## 10. Reproducibility

Run the analysis from the project root with the project virtual environment activated:

```bash
python analyze_disability_opportunity.py
```

The script generates the analytical CSV in the `clean_data` directory.

## 11. Research Principle

This project distinguishes between population characteristics, potential service needs, actual residential care demand, and viable provider opportunities.

No county should be identified as an underserved market based on disability prevalence alone.