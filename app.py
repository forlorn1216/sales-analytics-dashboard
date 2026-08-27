import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Sales & Profit Dashboard",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv("data/store_sales_data.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Order Month"] = df["Order Date"].dt.month

st.title("📊 Sales & Profit Analytics")

st.write(
    "Interactive dashboard for analyzing sales, profitability, "
    "customers, products, regions, and shipping performance."
)

st.sidebar.header("Filters")

region = st.sidebar.selectbox(
    "Region",
    ["All"] + sorted(df["Region"].unique().tolist())
)

segment = st.sidebar.selectbox(
    "Segment",
    ["All"] + sorted(df["Segment"].unique().tolist())
)

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(df["Category of Goods"].unique().tolist())
)

filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == region
    ]

if segment != "All":
    filtered_df = filtered_df[
        filtered_df["Segment"] == segment
    ]

if category != "All":
    filtered_df = filtered_df[
        filtered_df["Category of Goods"] == category
    ]

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0
    else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Sales",
    f"₹{total_sales:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

col4.metric(
    "Quantity Sold",
    f"{total_quantity:,}"
)

st.subheader("Filtered Data")

st.dataframe(
    filtered_df.head(100),
    use_container_width=True
)

st.subheader("Monthly Sales & Profit")

monthly_performance = (
    filtered_df
    .groupby("Order Month")[["Sales", "Profit"]]
    .sum()
    .reset_index()
)

st.line_chart(
    monthly_performance,
    x="Order Month",
    y=["Sales", "Profit"]
)

st.subheader("Sales & Profit by Category")

category_performance = (
    filtered_df
    .groupby("Category of Goods")[["Sales", "Profit"]]
    .sum()
    .reset_index()
)

st.bar_chart(
    category_performance,
    x="Category of Goods",
    y=["Sales", "Profit"]
)

st.subheader("Sales & Profit by Region")

region_performance = (
    filtered_df
    .groupby("Region")[["Sales", "Profit"]]
    .sum()
    .reset_index()
)

st.bar_chart(
    region_performance,
    x="Region",
    y=["Sales", "Profit"]
)

st.subheader("Average Shipping Time by Shipping Mode")

filtered_df["Shipping Days"] = (
    filtered_df["Ship Date"] - filtered_df["Order Date"]
).dt.days

shipping_performance = (
    filtered_df
    .groupby("Ship Mode")["Shipping Days"]
    .mean()
    .reset_index()
)

st.bar_chart(
    shipping_performance,
    x="Ship Mode",
    y="Shipping Days"
)

st.subheader("Top 10 Customers by Sales")

customer_performance = (
    filtered_df
    .groupby(["Customer ID", "Customer Name"])[
        ["Sales", "Profit", "Quantity"]
    ]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
    .head(10)
    .reset_index(drop=True)
)

customer_performance["Profit Margin"] = (
    customer_performance["Profit"]
    / customer_performance["Sales"]
    * 100
)

customer_performance["Profit Margin"] = (
    customer_performance["Profit Margin"].round(2)
)

st.dataframe(
    customer_performance,
    use_container_width=True
)

st.subheader("Top 10 Products by Sales")

product_performance = (
    filtered_df
    .groupby(["Product ID", "Product Name"])[
        ["Sales", "Profit", "Quantity"]
    ]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
    .head(10)
    .reset_index(drop=True)
)

product_performance["Profit Margin"] = (
    product_performance["Profit"]
    / product_performance["Sales"]
    * 100
)

product_performance["Profit Margin"] = (
    product_performance["Profit Margin"].round(2)
)

st.dataframe(
    product_performance,
    use_container_width=True
)

st.subheader("Discount vs Profit")

discount_performance = (
    filtered_df
    .groupby("Discount")[["Sales", "Profit"]]
    .mean()
    .reset_index()
)

st.line_chart(
    discount_performance,
    x="Discount",
    y="Profit"
)