"""Extract: download the raw data and keep it unchanged (bronze)."""
import os, urllib.request
import duckdb

URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
os.makedirs("data", exist_ok=True)
urllib.request.urlretrieve(URL, "data/raw.csv")
duckdb.sql("""
    COPY (SELECT * FROM read_csv('data/raw.csv', sample_size=-1))
    TO 'data/bronze.parquet' (FORMAT parquet)
""")
os.remove("data/raw.csv")
print("bronze rows:", duckdb.sql("SELECT COUNT(*) FROM 'data/bronze.parquet'").fetchall()[0][0])
