import streamlit as st
import pandas as pd
import plotly.express as px
from Database import get_connection

# ==========================
# PAGE CONFIG
# ==========================

st.set_page_config(
    page_title="International Debt Dashboard",
    page_icon="🌐",
    layout="wide"
)

# ==========================
# HEADER
# ==========================

st.title("🌐 International Debt Analysis Dashboard")
st.caption("Built with PostgreSQL • Streamlit • Plotly • Python")

st.markdown("---")

st.write("""
This dashboard provides insights into global debt across countries, indicators, and years.
Use filters on the left to explore the data.
""")

st.markdown("---")

# ==========================
# LOAD DATA
# ==========================

@st.cache_data
def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM international_dept;", conn)
    conn.close()
    return df

df = load_data()

# ==========================
# SIDEBAR FILTERS
# ==========================

st.sidebar.header("🎛 Filters")

country = st.sidebar.selectbox(
    "Country",
    ["All"] + sorted(df["country_name"].dropna().unique())
)

indicator = st.sidebar.selectbox(
    "Indicator",
    ["All"] + sorted(df["series_name"].dropna().unique())
)

year = st.sidebar.selectbox(
    "Year",
    ["All"] + sorted(df["year"].dropna().unique())
)

# ==========================
# FILTER DATA
# ==========================

filtered_df = df.copy()

if country != "All":
    filtered_df = filtered_df[filtered_df["country_name"] == country]

if indicator != "All":
    filtered_df = filtered_df[filtered_df["series_name"] == indicator]

if year != "All":
    filtered_df = filtered_df[filtered_df["year"] == year]

# ==========================
# KPI SECTION
# ==========================

total_countries = filtered_df["country_name"].nunique()
total_indicators = filtered_df["series_name"].nunique()
total_years = filtered_df["year"].nunique()
total_debt = round(filtered_df["dept"].sum() / 1_000_000_000_000, 2)

st.subheader("📊 Key Metrics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🌍 Countries", total_countries)
c2.metric("📊 Indicators", total_indicators)
c3.metric("📅 Years", total_years)
c4.metric("💰 Debt (Trillion USD)", total_debt)

st.markdown("---")

# ==========================
# ROW 1: COUNTRY + INDICATORS
# ==========================

col1, col2 = st.columns(2)

with col1:

    st.subheader("🌍 Top 10 Countries")

    country_debt = (
        filtered_df.groupby("country_name")["dept"]
        .sum()
        .reset_index()
        .sort_values(by="dept", ascending=False)
        .head(10)
    )

    fig = px.bar(
        country_debt,
        x="country_name",
        y="dept",
        color="dept"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("📊 Top 10 Indicators")

    indicator_debt = (
        filtered_df.groupby("series_name")["dept"]
        .sum()
        .reset_index()
        .sort_values(by="dept", ascending=False)
        .head(10)
    )

    fig = px.bar(
        indicator_debt,
        x="dept",
        y="series_name",
        orientation="h",
        color="dept"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# ROW 2: TREND + TREEMAP
# ==========================

col3, col4 = st.columns(2)

with col3:

    st.subheader("📈 Debt Trend Over Years")

    year_debt = (
        filtered_df.groupby("year")["dept"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        year_debt,
        x="year",
        y="dept"
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:

    st.subheader("🌍 Country-wise Distribution")

    country_dist = (
        filtered_df.groupby("country_name")["dept"]
        .sum()
        .reset_index()
    )

    fig = px.treemap(
        country_dist,
        path=["country_name"],
        values="dept"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# DATA TABLE (LIMITED)
# ==========================

st.markdown("---")

st.subheader("📋 Dataset Preview")

st.info("Showing first 1000 rows for performance")

st.dataframe(filtered_df.head(1000), use_container_width=True)

# ==========================
# FOOTER
# ==========================

st.markdown("---")

st.caption("🌐 International Debt Analysis Dashboard")
st.caption("Built with PostgreSQL • Streamlit • Plotly • Python")