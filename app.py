import duckdb
import streamlit as st

st.set_page_config(page_title="CarbonTrail", page_icon="🌏", layout="wide")
st.title("🌏 CarbonTrail")
st.caption("Tracing where the world's CO₂ comes from, one year at a time. Data: Our World in Data.")

JOIN = "'data/fact_emissions.parquet' f JOIN 'data/dim_country.parquet' d USING (iso_code)"

def query(sql, args=()):
    return duckdb.sql(sql, params=list(args)).to_arrow_table()

countries = query("SELECT country FROM 'data/dim_country.parquet' ORDER BY 1")["country"].to_pylist()
years = query("SELECT DISTINCT year FROM 'data/fact_emissions.parquet' ORDER BY 1 DESC")["year"].to_pylist()
country = st.sidebar.selectbox("Country", countries, index=countries.index("Philippines"))
year = st.sidebar.selectbox("Year", years)

row = query(f"SELECT co2, co2_per_capita FROM {JOIN} WHERE country = ? AND year = ?", (country, year)).to_pylist()
a, b = st.columns(2)
show = lambda key: f"{row[0][key]:,.2f}" if row and row[0][key] is not None else "No data"
a.metric("Total CO₂ (million tonnes)", show("co2"))
b.metric("CO₂ per person (tonnes)", show("co2_per_capita"))

st.subheader(f"{country}: emissions over time")
st.line_chart(query(f"SELECT CAST(year AS VARCHAR) AS year, co2 FROM {JOIN} WHERE country = ? ORDER BY 1", (country,)), x="year", y="co2")

st.subheader(f"{country}: emissions by fuel")
st.area_chart(query(f"""SELECT CAST(year AS VARCHAR) AS year, coal_co2 AS coal, oil_co2 AS oil, gas_co2 AS gas
    FROM {JOIN} WHERE country = ? ORDER BY 1""", (country,)), x="year", y=["coal", "oil", "gas"])

st.subheader(f"Top 10 emitters in {year}")
st.bar_chart(query(f"SELECT country, co2 FROM {JOIN} WHERE year = ? ORDER BY co2 DESC LIMIT 10", (year,)),
             x="country", y="co2", horizontal=True)
