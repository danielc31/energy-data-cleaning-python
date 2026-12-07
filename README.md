# Powering the Energy Transition: Data Pipeline for Emerging Market Financing

## Project Context
This is the first phase of a simulated analytical case study designed for a Multilateral Development Bank (such as CABEI or IDB), with the objective of evaluating emerging markets globally and prioritizing which countries are the strongest candidates to receive financing over the next three years. Using the historical dataset from Our World in Data (OWID), this repository documents the data cleaning, filtering, and structuring process in Python to prepare the data for exploratory SQL analysis and an executive Power BI dashboard.

## Data Cleaning & Transformation Decisions

* **Removal of Regional Aggregates:** Rows with null values in the `iso_code` column were removed to filter out continental and income aggregates (such as *World* or *Africa*) and keep only sovereign countries.
* **Time Window Scoping (2000–2024):** The dataset includes historical records dating back to 1700, when modern technologies like solar power did not exist. The time frame was narrowed to 2000–2024 to focus on the last 25 years of modern energy transition.
* **Dimensionality Reduction (130 to 13 Columns):** Unnecessary variables were dropped to retain only four core analytical blocks aligned with the business objective:
  * *Identifiers & Context:* `iso_code`, `country`, `year`, `population`
  * *Economic Engine:* `gdp`
  * *Energy Efficiency & Environmental Impact:* `total_energy_twh`, `total_energy_per_gdp_kwh_per_dollar`, `electricity_carbon_intensity_gco2eq_per_kwh`, `electricity_emissions_mtco2eq`
  * *Energy Mix Transition:* `renewables_electricity_share_pct`, `fossil_fuels_electricity_share_pct`, `solar_electricity_twh`, `wind_electricity_twh`
* **Star Schema Normalization & Null Handling:** The cleaned dataset was split into a dimension table (`dim_countries`) and a longitudinal fact table (`fact_energy_efficiency`). Null values inside the fact table were intentionally preserved—as they correspond to small territories, missing reports, or publication lags—since imputing them with `0` would distort regional averages and growth rates in SQL and Power BI.

## Repository Files & Next Steps

* **Current Deliverables:** `data_cleaning_python.py` (Python cleaning script), `dim_countries.csv` (country dimension table), and `fact_energy_efficiency.csv` (cleaned longitudinal fact table).
* **In Progress:** Exploratory SQL analysis (renewable momentum rankings and GDP-energy decoupling) followed by an executive dashboard in Power BI.
