
# Child Malnutrition in Africa: A Public Health Data Analysis

**Author:** Rachael Hinga

## Project Overview
This project analyses historical WHO child growth and malnutrition survey data across 54 African countries. It focuses on stunting, wasting and underweight among children under five.

## Business Problem
Public health stakeholders need evidence to understand child malnutrition patterns and identify population groups requiring greater nutrition support.

## Dataset
- Source: WHO Global Database on Child Growth and Malnutrition
- Countries: 54
- Cleaned observations: 7,446
- Survey coverage: 1974–2024
- Population: Children aged 0–4.99 years

## Key Findings
- Average stunting: 32.97%
- Average wasting: 8.02%
- Average underweight: 18.53%
- Rural stunting: 37.58%
- Urban stunting: 26.29%
- Rural–urban stunting gap: 11.29 percentage points
- Poorest–richest stunting gap: 19.28 percentage points
- Burundi had the highest historical average stunting: 53.91%

A Welch's t-test found a statistically significant difference between rural and urban stunting observations (p < 0.05).

These figures are unweighted averages of available historical survey records, not current population-weighted prevalence estimates.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, SQL, SciPy, Google Colab and Excel.

## Recommendations
1. Prioritize areas with high historical stunting.
2. Strengthen rural nutrition services.
3. Address socioeconomic inequalities affecting child nutrition.
4. Improve maternal nutrition education.
5. Strengthen nutrition data collection and monitoring.

## Limitations
- Survey coverage varies by country and year.
- Some subgroup variables have missing values.
- Averages are not population-weighted.
- Statistical testing does not account for possible survey-level clustering.
- Findings do not establish causation.

## Repository Structure
- data/: Original workbook, cleaned dataset, database and documentation.
- src/: Reusable Python cleaning script.
- notebooks/: Data cleaning, EDA and analysis notebooks.
- sql/: SQL analysis queries.
- reports/: Ethics statement, KPI results and project reports.

## Reproducibility
The repository includes the cleaning script, cleaned data, SQLite database, SQL queries and analysis notebooks.

## Live Dashboard

Explore the interactive Child Malnutrition Dashboard:

[Open Live Dashboard](https://plp-capstone-c-rachael-hinga-rvcurcajyvtqoty9p5xgnh.streamlit.app/)

## Capstone Presentation

**Project Presentation Video:** [Watch Rachael Hinga's Capstone Presentation](https://drive.google.com/file/d/18p8jvCeB3wgBlyY9J9Vbj-hMw3s7sL8x/view?usp=sharing)

## Author
Rachael Hinga

Public Health Nutrition | Data Analytics
