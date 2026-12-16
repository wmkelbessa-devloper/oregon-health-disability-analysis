
# Population Visualization Workflow

## 1. Purpose

This document describes the methodology used to create county-level population percentage visualizations for Oregon.

The visualizations compare population forecasts for 2025 and 2035 using data from the Portland State University (PSU) Population Research Center.

The analysis focuses on two measures:

1. Projected population growth between 2025 and 2035.
2. The percentage of each county's population aged 65 and older.

## 2. Input Data

**Input file:** `clean_data/county_population_2025_2035.csv`

**Source:** Portland State University Population Research Center.

**Worksheet used in the original workbook:** `age_specific_combined_results`

**Analysis years:** 2025 and 2035.

**Geographic coverage:** 35 Oregon counties.

Multnomah County is excluded because compatible age-specific population forecast data was not available in the PSU dataset used for this analysis.

## 3. Visualization One: Population Growth Percentage

### Objective

Measure the projected percentage change in total population between 2025 and 2035 for each county.

### Calculation

Population growth percentage is calculated as:

Population Growth (%) = ((Population in 2035 - Population in 2025) / Population in 2025) × 100

### Interpretation

- A positive percentage indicates projected population growth.
- A negative percentage indicates projected population decline.
- The percentage represents change over the full ten-year period, not annual growth.

### Output

`outputs/county_population_growth_percentage_2025_2035.png`

## 4. Visualization Two: Population Aged 65+

### Objective

Compare the percentage of each county's total population aged 65 and older in 2025 and 2035.

### Calculation

Population Aged 65+ (%) = (Population Aged 65+ / Total Population) × 100

The calculation is performed separately for each county and year.

### Interpretation

The visualization compares the share of older residents in each county's projected population.

An increase indicates that people aged 65 and older represent a larger share of that county's population in 2035 than in 2025.

This measure describes population age composition. It does not measure disability prevalence or future demand for services directly.

### Output

`outputs/county_population_65_plus_percentage_2025_2035.png`

## 5. Visualization Design

Both charts use vertical column plots.

- X-axis: County names.
- Y-axis: Percentage values.
- Data labels: Percentage values displayed above the columns.
- Population growth: One column per county.
- Age 65+: Two columns per county, comparing 2025 and 2035.

Matplotlib is used to generate the visualizations.

## 6. Reproducibility

The visualizations are generated using:

`visualize_population.py`

Run the following command from the project directory:

```bash
python visualize_population.py
```

The script validates the input data before generating the charts.

Validation includes:

- Required column checks.
- Numeric data checks.
- Duplicate county-year checks.
- Expected year checks.
- Positive population denominator checks.
- Missing population value checks.

## 7. Summary Statistics and Interpretation

The initial analysis reported an average county population growth of 5.00% between 2025 and 2035.

This is the unweighted arithmetic mean of the 35 individual county growth percentages.

It is not the combined population growth rate across all counties.

The average 65+ population share in 2025 was reported as 25.15%, also representing an unweighted average of county percentages.

County-level percentages should be interpreted alongside population size, geographic coverage, and forecast uncertainty.

## 8. Limitations

- Only 35 counties are represented.
- Multnomah County is excluded.
- Population forecasts are estimates of future population, not guaranteed outcomes.
- Long-term demographic forecasts contain uncertainty.
- An unweighted county average gives each county equal influence regardless of population size.
- The age 65+ share does not indicate disability prevalence.
- These visualizations do not independently forecast disability-related service needs.

## 9. Output Files

| File | Description |
|---|---|
| `county_population_growth_percentage_2025_2035.png` | Projected population growth by county |
| `county_population_65_plus_percentage_2025_2035.png` | County population aged 65+ comparison |

## 10. Research Integrity

All calculations use the documented source dataset.

No missing Multnomah County values are invented or estimated in these visualizations.

The analysis distinguishes population growth, age composition, and disability estimates rather than treating them as interchangeable measures.
