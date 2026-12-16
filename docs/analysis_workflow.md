# Population Analysis Workflow

## Objective

Calculate total population and the population aged 65 and older for the 35 counties included in the PSU population forecast dataset, comparing 2025 and 2035.

## Processing Steps

1. Load the original Excel workbook using pandas.
2. Select the `age_specific_combined_results` worksheet.
3. Validate required columns.
4. Filter records to 2025 and 2035.
5. Group population records by year and county.
6. Sum all age and sex groups to calculate total population.
7. Sum age groups 65–69, 70–74, 75–79, 80–84, and 85+ to calculate population aged 65+.
8. Calculate the percentage aged 65+.
9. Validate results and export the processed dataset to CSV.

## Output

`clean_data/county_population_2025_2035.csv`

- 70 records
- 35 counties
- 2 analysis years
- 5 output columns

## Verified Results

| Year | Total Population | Population Aged 65+ |
|---|---:|---:|
| 2025 | 3,554,336 | 756,790 |
| 2035 | 3,834,815 | 877,825 |

## Quality Controls

- Required columns checked before analysis.
- Missing values in required fields rejected.
- Missing 65+ age-group results rejected.
- Zero or negative total population rejected.
- County/year merge validated as one-to-one.
- Output sorted by year and county.
- Results compared with the previously validated dataset.

## Geographic Limitation

The source workbook contains 35 counties and excludes Multnomah County. These results must not be described as complete statewide population totals.

## Reproducibility

Run from the project root with the project Python environment activated:

`python analyze_population.py`

The script regenerates the cleaned population CSV from the original workbook.
