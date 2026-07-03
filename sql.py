

import streamlit as st
from Database import run_query

st.set_page_config(
    page_title="International Debt Analysis System",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 International Debt Analysis System")

st.subheader("📊 SQL Query Explorer")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("📊 **30 SQL Queries**")

with col2:
    st.success("🗄️ PostgreSQL Database")

with col3:
    st.warning("📈 Interactive Dashboard")

st.markdown("---")

st.sidebar.title("🌍 International Debt Analysis")

category = st.sidebar.selectbox(
    "📂 Select Query Category",
    [
        "Basic SQL Queries",
        "Intermediate SQL Queries",
        "Advanced SQL Queries"
    ]
)

basic_queries = [
    "1. Retrieve all distinct country names",
    "2. Count total number of countries",
    "3. Find total number of indicators",
    "4. Display first 10 records",
    "5. Calculate total global debt",
    "6. List all unique indicator names",
    "7. Number of records for each country",
    "8. Records where debt > 1 Billion",
    "9. Minimum, Maximum and Average Debt",
    "10. Count total records"
]

intermediate_queries = [
    "11. Total debt for each country",
    "12. Top 10 countries with highest debt",
    "13. Average debt per country",
    "14. Total debt for each indicator",
    "15. Indicator with highest total debt",
    "16. Country with lowest total debt",
    "17. Total debt for each country and indicator",
    "18. Number of indicators for each country",
    "19. Countries above global average debt",
    "20. Rank countries based on total debt"
]

advanced_queries = [
    "21. Top 5 indicators contributing most to global debt",
    "22. Percentage contribution of each country",
    "23. Top 3 countries for each indicator",
    "24. Difference between maximum and minimum debt",
    "25. View for Top 10 countries",
    "26. Categorize countries by debt",
    "27. Cumulative debt using window function",
    "28. Indicators above overall average debt",
    "29. Countries contributing more than 5% of global debt",
    "30. Most dominant indicator for each country"
]

if category == "Basic SQL Queries":
    query = st.sidebar.selectbox("📝 Select SQL Query", basic_queries)

elif category == "Intermediate SQL Queries":
    query = st.sidebar.selectbox("📝 Select SQL Query", intermediate_queries)

else:
    query = st.sidebar.selectbox("📝 Select SQL Query", advanced_queries)

query_dict = {

    # ---------- BASIC ----------

    "1. Retrieve all distinct country names":
    """
    SELECT DISTINCT country_name
    FROM international_dept;
    """,

    "2. Count total number of countries":
    """
    SELECT COUNT(DISTINCT country_name) AS total_countries
    FROM international_dept;
    """,

    "3. Find total number of indicators":
    """
    SELECT COUNT(DISTINCT series_name) AS total_indicators
    FROM international_dept;
    """,

    "4. Display first 10 records":
    """
    SELECT *
    FROM international_dept
    LIMIT 10;
    """,

    "5. Calculate total global debt":
    """
    SELECT SUM(dept) AS total_global_debt
    FROM international_dept;
    """,

    "6. List all unique indicator names":
"""
SELECT DISTINCT series_name
FROM international_dept;
""",

"7. Number of records for each country":
"""
SELECT country_name,
       COUNT(*) AS total_records
FROM international_dept
GROUP BY country_name
ORDER BY total_records DESC;
""",

"8. Records where debt > 1 Billion":
"""
SELECT *
FROM international_dept
WHERE dept > 1000000000;
""",

"9. Minimum, Maximum and Average Debt":
"""
SELECT
MIN(dept) AS minimum_debt,
MAX(dept) AS maximum_debt,
ROUND(AVG(dept)::numeric,2) AS average_debt
FROM international_dept;
""",

"10. Count total records":
"""
SELECT COUNT(*) AS total_records
FROM international_dept;
""",

# ---------- INTERMEDIATE ----------

"11. Total debt for each country":
"""
SELECT country_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY country_name
ORDER BY total_debt DESC;
""",

"12. Top 10 countries with highest debt":
"""
SELECT country_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY country_name
ORDER BY total_debt DESC
LIMIT 10;
""",

"13. Average debt per country":
"""
SELECT country_name,
       ROUND(AVG(dept)::numeric,2) AS average_debt
FROM international_dept
GROUP BY country_name
ORDER BY average_debt DESC;
""",

"14. Total debt for each indicator":
"""
SELECT series_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY series_name
ORDER BY total_debt DESC;
""",

"15. Indicator with highest total debt":
"""
SELECT series_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY series_name
ORDER BY total_debt DESC
LIMIT 1;
""",

"16. Country with lowest total debt":
"""
SELECT country_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY country_name
ORDER BY total_debt ASC
LIMIT 1;
""",

"17. Total debt for each country and indicator":
"""
SELECT country_name,
       series_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY country_name, series_name
ORDER BY country_name;
""",

"18. Number of indicators for each country":
"""
SELECT country_name,
       COUNT(DISTINCT series_name) AS total_indicators
FROM international_dept
GROUP BY country_name
ORDER BY total_indicators DESC;
""",

"19. Countries above global average debt":
"""
SELECT country_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY country_name
HAVING SUM(dept) >
(
    SELECT AVG(country_total)
    FROM
    (
        SELECT SUM(dept) AS country_total
        FROM international_dept
        GROUP BY country_name
    ) t
)
ORDER BY total_debt DESC;
""",

"20. Rank countries based on total debt":
"""
SELECT country_name,
       SUM(dept) AS total_debt,
       RANK() OVER(ORDER BY SUM(dept) DESC) AS rank_no
FROM international_dept
GROUP BY country_name;
""",

# ---------- ADVANCED ----------

"21. Top 5 indicators contributing most to global debt":
"""
SELECT series_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY series_name
ORDER BY total_debt DESC
LIMIT 5;
""",

"22. Percentage contribution of each country":
"""
SELECT country_name,
       SUM(dept) AS total_debt,
       ROUND(
           (
               SUM(dept) /
               (SELECT SUM(dept) FROM international_dept)
           )::numeric * 100,
           2
       ) AS contribution_percentage
FROM international_dept
GROUP BY country_name
ORDER BY contribution_percentage DESC;
""",

"23. Top 3 countries for each indicator":
"""
SELECT *
FROM
(
    SELECT country_name,
           series_name,
           SUM(dept) AS total_debt,
           RANK() OVER(
               PARTITION BY series_name
               ORDER BY SUM(dept) DESC
           ) AS rank_no
    FROM international_dept
    GROUP BY country_name, series_name
) ranked
WHERE rank_no <= 3;
""",

"24. Difference between maximum and minimum debt":
"""
SELECT country_name,
       MAX(dept) AS maximum_debt,
       MIN(dept) AS minimum_debt,
       MAX(dept)-MIN(dept) AS debt_difference
FROM international_dept
GROUP BY country_name
ORDER BY debt_difference DESC;
""",

"25. View for Top 10 countries":
"""
SELECT country_name,
       SUM(dept) AS total_debt
FROM international_dept
GROUP BY country_name
ORDER BY total_debt DESC
LIMIT 10;
""",

"26. Categorize countries by debt":
"""
SELECT country_name,
       SUM(dept) AS total_debt,
       CASE
           WHEN SUM(dept) >= 1000000000000 THEN 'High Debt'
           WHEN SUM(dept) >= 100000000000 THEN 'Medium Debt'
           ELSE 'Low Debt'
       END AS debt_category
FROM international_dept
GROUP BY country_name
ORDER BY total_debt DESC;
""",

"27. Cumulative debt using window function":
"""
SELECT country_name,
       SUM(dept) AS total_debt,
       SUM(SUM(dept)) OVER(
           ORDER BY SUM(dept) DESC
       ) AS cumulative_debt
FROM international_dept
GROUP BY country_name;
""",

"28. Indicators above overall average debt":
"""
SELECT series_name,
       AVG(dept) AS average_debt
FROM international_dept
GROUP BY series_name
HAVING AVG(dept) >
(
    SELECT AVG(dept)
    FROM international_dept
)
ORDER BY average_debt DESC;
""",

"29. Countries contributing more than 5% of global debt":
"""
SELECT country_name,
       SUM(dept) AS total_debt,
       ROUND(
           (
               SUM(dept) /
               (SELECT SUM(dept) FROM international_dept)
           )::numeric * 100,
           2
       ) AS contribution_percentage
FROM international_dept
GROUP BY country_name
HAVING
(
    SUM(dept) /
    (SELECT SUM(dept) FROM international_dept)
) * 100 > 5
ORDER BY contribution_percentage DESC;
""",

"30. Most dominant indicator for each country":
"""
SELECT *
FROM
(
    SELECT country_name,
           series_name,
           SUM(dept) AS total_debt,
           RANK() OVER(
               PARTITION BY country_name
               ORDER BY SUM(dept) DESC
           ) AS rank_no
    FROM international_dept
    GROUP BY country_name, series_name
) ranked
WHERE rank_no = 1;
"""
}

st.markdown("---")

run = st.sidebar.button("🚀 Run Selected Query")

if run:

    sql = query_dict.get(query)

    if sql:

        try:

            df = run_query(sql)

            st.success("✅ Query Executed Successfully!")

            st.dataframe(df, use_container_width=True)

        except Exception as e:

            st.error(f"❌ {e}")