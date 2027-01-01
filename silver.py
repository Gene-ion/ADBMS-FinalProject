"""Transform: clean the bronze data (silver)."""
import duckdb

duckdb.sql("""
    COPY (
        SELECT DISTINCT
            TRIM(country) AS country,
            iso_code,
            CAST(year AS INTEGER) AS year,
            CAST(population AS BIGINT) AS population,
            co2, co2_per_capita, coal_co2, oil_co2, gas_co2
        FROM 'data/bronze.parquet'
        WHERE LENGTH(iso_code) = 3      -- real countries only, no regions or totals
          AND year >= 1990
          AND co2 IS NOT NULL
    ) TO 'data/silver.parquet' (FORMAT parquet)
""")
print("silver rows:", duckdb.sql("SELECT COUNT(*) FROM 'data/silver.parquet'").fetchall()[0][0])
