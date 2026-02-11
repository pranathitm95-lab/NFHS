import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Dashboard")

# -----------------------------
# Generate Sample Data
# -----------------------------
np.random.seed(42)

dates = pd.date_range(start="2024-01-01", periods=180)
regions = ["North", "South", "East", "West"]
products = ["Product A", "Product B", "Product C"]

data = pd.DataFrame({
    "Date": np.random.choice(dates, 1000),
    "Region": np.random.choice(regions, 1000),
    "Product": np.random.choice(products, 1000),
    "Sales": np.random.randint(100, 1000, 1000),
    "Profit": np.random.randint(50, 500, 1000)
})

data = data.sort_values("Date")

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("🔎 Filter Data")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=data["Region"].unique(),
    default=data["Region"].unique()
)

selected_product = st.sidebar.multiselect(
    "Select Product",
    options=data["Product"].unique(),
    default=data["Product"].unique()
)

# Filter Data
filtered_data = data[
    (data["Region"].isin(selected_region)) &
    (data["Product"].isin(selected_product))
]

# -----------------------------
# KPI Metrics
# -----------------------------
total_sales = filtered_data["Sales"].sum()
total_profit = filtered_data["Profit"].sum()
avg_sales = filtered_data["Sales"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"${total_sales:,.0f}")
col2.metric("📈 Total Profit", f"${total_profit:,.0f}")
col3.metric("📊 Avg Sales", f"${avg_sales:,.0f}")

# -----------------------------
# Charts
# -----------------------------
st.subheader("Sales Trend Over Time")

sales_trend = filtered_data.groupby("Date")["Sales"].sum().reset_index()

fig_line = px.line(
    sales_trend,
    x="Date",
    y="Sales",
    title="Daily Sales Trend"
)

st.plotly_chart(fig_line, use_container_width=True)

st.subheader("Sales by Region")

region_sales = filtered_data.groupby("Region")["Sales"].sum().reset_index()

fig_bar = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Region",
    title="Total Sales by Region"
)

st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# Data Table
# -----------------------------
st.subheader("📋 Filtered Data")
st.dataframe(filtered_data)
