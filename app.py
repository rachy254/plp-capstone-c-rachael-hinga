
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Child Malnutrition in Africa",
    page_icon="🌍",
    layout="wide"
)

st.title("Child Malnutrition in Africa")
st.subheader("A Public Health Data Analysis")
st.write("Historical analysis of stunting, wasting and underweight among children under five across 54 African countries.")

# Load dataset
project_root = Path(__file__).resolve().parent
data_path = project_root / "data" / "africa_child_malnutrition_clean.csv"

df = pd.read_csv(data_path)

indicators = ["HA_2", "WH_2", "WA_2"]

# Sidebar filters
st.sidebar.header("Dashboard Filters")

countries = sorted(df["NAME_SHORT_EN"].dropna().unique())
selected_countries = st.sidebar.multiselect(
    "Select countries",
    countries,
    default=countries
)

filtered_df = df[df["NAME_SHORT_EN"].isin(selected_countries)]

# Overall KPIs
st.header("Overall Malnutrition Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Average Stunting", f"{filtered_df['HA_2'].mean():.2f}%")
col2.metric("Average Wasting", f"{filtered_df['WH_2'].mean():.2f}%")
col3.metric("Average Underweight", f"{filtered_df['WA_2'].mean():.2f}%")

# Country comparison
st.header("Country-Level Comparison")

country_summary = (
    filtered_df.groupby("NAME_SHORT_EN")[indicators]
    .mean()
    .reset_index()
    .sort_values("HA_2", ascending=False)
)

fig1 = px.bar(
    country_summary,
    x="NAME_SHORT_EN",
    y="HA_2",
    title="Average Stunting by Country",
    labels={
        "NAME_SHORT_EN": "Country",
        "HA_2": "Average Stunting (%)"
    }
)

st.plotly_chart(fig1, use_container_width=True)

# Rural versus urban
st.header("Rural versus Urban Comparison")

area_summary = (
    filtered_df[
        filtered_df["AREA"].isin(["NUTRITION_RUR", "NUTRITION_URB"])
    ]
    .groupby("AREA")[indicators]
    .mean()
    .reset_index()
)

area_summary["AREA"] = area_summary["AREA"].map({
    "NUTRITION_RUR": "Rural",
    "NUTRITION_URB": "Urban"
})

fig2 = px.bar(
    area_summary,
    x="AREA",
    y=indicators,
    barmode="group",
    title="Malnutrition in Rural and Urban Areas"
)

st.plotly_chart(fig2, use_container_width=True)

# Wealth comparison
st.header("Malnutrition by Household Wealth")

wealth_summary = (
    filtered_df[
        filtered_df["WEALTHQ"].isin(["WQ1", "WQ2", "WQ3", "WQ4", "WQ5"])
    ]
    .groupby("WEALTHQ")[indicators]
    .mean()
    .reset_index()
)

fig3 = px.bar(
    wealth_summary,
    x="WEALTHQ",
    y="HA_2",
    title="Stunting by Household Wealth Quintile",
    labels={
        "WEALTHQ": "Wealth Quintile",
        "HA_2": "Average Stunting (%)"
    }
)

st.plotly_chart(fig3, use_container_width=True)

# Maternal education
st.header("Malnutrition by Maternal Education")

education_summary = (
    filtered_df[
        filtered_df["MEDUC"].isin(["MEDUC_1", "MEDUC_2", "MEDUC_3"])
    ]
    .groupby("MEDUC")[indicators]
    .mean()
    .reset_index()
)

fig4 = px.bar(
    education_summary,
    x="MEDUC",
    y="HA_2",
    title="Stunting by Maternal Education",
    labels={
        "MEDUC": "Maternal Education",
        "HA_2": "Average Stunting (%)"
    }
)

st.plotly_chart(fig4, use_container_width=True)

# Data table
st.header("Country Summary Table")
st.dataframe(country_summary, use_container_width=True)

st.caption(
    "Source: WHO Global Database on Child Growth and Malnutrition. "
    "Results are historical unweighted averages of available survey observations, "
    "not current population-weighted prevalence estimates."
)
