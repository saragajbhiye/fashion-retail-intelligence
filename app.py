import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Maison Metrics", layout="wide")

db_path = Path(__file__).with_name("retail.db")
with sqlite3.connect(db_path) as conn:
    df = pd.read_sql_query("SELECT * FROM sales", conn)

df["date"] = pd.to_datetime(df["date"])

st.title("Maison Metrics")
st.caption("Fashion retail analytics · Synthetic data · USD")

categories = sorted(df["category"].unique())
selected = st.sidebar.multiselect(
    "Product categories", categories, default=categories
)
filtered = df[df["category"].isin(selected)]

if filtered.empty:
    st.info("Select at least one category to see results.")
    st.stop()

revenue = filtered["revenue"].sum()
orders = filtered["order_id"].nunique()

a, b, c = st.columns(3)
a.metric("Revenue", f"${revenue:,.0f}")
b.metric("Orders", f"{orders:,}")
c.metric("Average order value", f"${revenue / orders:,.2f}")

monthly = (
    filtered.assign(month=filtered["date"].dt.strftime("%Y-%m"))
    .groupby("month", as_index=False)["revenue"].sum()
)

st.subheader("Monthly revenue")
st.plotly_chart(
    px.line(monthly, x="month", y="revenue", markers=True),
    width="stretch"
)

st.subheader("Revenue by category")
category = filtered.groupby("category", as_index=False)["revenue"].sum()
st.plotly_chart(
    px.bar(category, x="category", y="revenue"),
    width="stretch"
)
