"""Load: build a small star schema for the dashboard (gold)."""
import duckdb

def save(name, query):
    duckdb.sql(f"COPY ({query}) TO 'data/{name}.parquet' (FORMAT parquet)")
    print(name, duckdb.sql(f"SELECT COUNT(*) FROM 'data/{name}.parquet'").fetchall()[0][0])

save("dim_country", """
    SELECT iso_code, ARG_MAX(country, year) AS country
    FROM 'data/silver.parquet' GROUP BY iso_code
""")
save("fact_emissions", """
    SELECT iso_code, year, population, co2, co2_per_capita, coal_co2, oil_co2, gas_co2
    FROM 'data/silver.parquet'
""")
