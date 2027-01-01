# CarbonTrail
*Tracing where the world's CO₂ comes from, one year at a time.*

ADBMS (DS313) final project by **Art Jhon Apugan** and **Armelgene Pagtalunan**.

## Pipeline
```mermaid
flowchart LR
  A[OWID CO2 CSV] --> B[bronze: raw] --> C[silver: cleaned] --> D[gold: star schema] --> E[Streamlit dashboard]
```

## ERD (gold layer)
```mermaid
erDiagram
  dim_country ||--o{ fact_emissions : has
  dim_country { string iso_code PK
    string country }
  fact_emissions { string iso_code FK
    int year
    bigint population
    double co2
    double co2_per_capita
    double coal_co2
    double oil_co2
    double gas_co2 }
```

## Run (Windows)
    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python bronze.py
    .venv\Scripts\python silver.py
    .venv\Scripts\python gold.py
    .venv\Scripts\python -m streamlit run app.py

## Cleaning rules
Kept countries with a 3-letter code, years 1990 onward, and rows with a CO2 value. Removed duplicates.

Source: https://github.com/owid/co2-data
