
# Dataset Documentation

## Dataset Title
WHO Global Database on Child Growth and Malnutrition

## Source
World Health Organization (WHO).

## Description
This project uses aggregated national survey observations
for children under five years across 54 African countries.

## Original File
expanded-format.xlsx

## Cleaned File
africa_child_malnutrition_clean.csv

## Database File
africa_malnutrition.db

## Dataset Coverage
- Countries: 54
- Cleaned observations: 7,446
- Survey years: 1974–2024
- Target population: Children aged 0–4.99 years
- Geographic level: National observations

## Main Indicators
- HA_2: Stunting prevalence (height-for-age below -2 SD).
- WH_2: Wasting prevalence (weight-for-height below -2 SD).
- WA_2: Underweight prevalence (weight-for-age below -2 SD).

## Data Preparation
The dataset was filtered to include African countries,
national-level observations and children under five.
Categorical spacing was standardized, indicator fields
were converted to numeric values, duplicate rows were removed,
and a survey date field was created from the mean survey year.

## Important Limitations
- Observations represent historical survey records, not
  necessarily current prevalence.
- Survey coverage varies across countries and years.
- Overall averages are unweighted averages of available records.
- SURVEY_DATE uses January 1 as a placeholder for MEAN_YEAR;
  it is not an exact survey date.
- Missing indicator and subgroup values are retained as missing.

## Privacy
The analysis uses aggregated survey data and does not
contain individual children's names or personal identifiers.

## Access
The original WHO workbook is stored in the data folder.
The cleaned CSV and SQLite database are also stored there.
