import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("Sales Insights Dashboard")

df = pd.read_csv("data/sales.csv", encoding="latin1")

df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# ---- Region Filter ----
selected_region = st.sidebar.selectbox("Select Region", ["All"] + list(df["Region"].unique()))

if selected_region != "All":
    df = df[df["Region"] == selected_region]

# ---- Year Filter ----
df["Year"] = df["Order Date"].dt.year

selected_year = st.sidebar.selectbox("Select Year", ["All"] + sorted(df["Year"].dropna().unique()))

if selected_year != "All":
    df = df[df["Year"] == selected_year]

# ---- Category Filter ----
selected_category = st.sidebar.selectbox("Select Category", ["All"] + list(df["Category"].unique()))

if selected_category != "All":
    df = df[df["Category"] == selected_category]

# ---- KPIs ----
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

st.write("Data Preview")
st.dataframe(df.head())

# ---- Sales Over Time ----
st.markdown("---")
st.subheader("Sales Over Time")

monthly_sales = df.resample("ME", on="Order Date")["Sales"].sum()

st.line_chart(monthly_sales)

col1, col2 = st.columns(2)

with col1:
    st.markdown("---")
    st.subheader("Monthly Sales")
    st.subheader("Sales by Category")
    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    fig = px.bar(
        category_sales,
        x=category_sales.index,
        y="Sales",
        color=category_sales.index,
        title="Sales by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("---")
    st.subheader("Profit by Category")
    category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
    fig = px.bar(
        category_profit,
        x=category_profit.index,
        y="Profit",
        color=category_profit.index,
        title="Profit by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("---")
    st.subheader("Top 10 Products by Sales")
    top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
    fig = px.bar(
        top_products,
        x=top_products.values,
        y=top_products.index,
        orientation="h",
        color=top_products.values,
        title="Top 10 Products by Sales"
    )

    st.plotly_chart(fig, use_container_width=True)

with col4:
    st.markdown("---")
    st.subheader("Top 10 States by Sales")
    top_states = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)
    fig = px.bar(
        top_states,
        x=top_states.values,
        y=top_states.index,
        orientation="h",
        color=top_states.values,
        title="Top 10 States by Sales"
    )

    st.plotly_chart(fig, use_container_width=True)


top_states = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)

st.bar_chart(top_states)

# ---- Profit vs Sales ----
st.markdown("---")
st.subheader("Sales Over Time")

fig = px.scatter(
    df,
    x="Sales",
    y="Profit",
    color="Category",
    hover_data=["Product Name"],
    title="Profit vs Sales Analysis"
)

st.plotly_chart(fig, use_container_width=True)

# ---- Key Insights ----
st.markdown("---")
st.subheader("Key Insights")

best_category = df.groupby("Category")["Sales"].sum().idxmax()
best_state = df.groupby("State")["Sales"].sum().idxmax()
top_product = df.groupby("Product Name")["Sales"].sum().idxmax()

st.write(f"• The highest sales come from the **{best_category}** category.")
st.write(f"• The top-performing state by sales is **{best_state}**.")
st.write(f"• The best-selling product is **{top_product}**.")