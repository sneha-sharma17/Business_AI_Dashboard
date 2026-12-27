
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# 3. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

selected_products = st.sidebar.multiselect(
    "Select Products",
    options=sorted(df["Product"].unique()),
    default=sorted(df["Product"].unique())
)

st.sidebar.subheader("Date Range")

start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=(
        df["Date"].min().date(),
        df["Date"].max().date()
    ),
    min_value=df["Date"].min().date(),
    max_value=df["Date"].max().date()
)

# Apply product filter
filtered_df = df[
    df["Product"].isin(selected_products)
].copy()

# Apply date filter
filtered_df = filtered_df[
    (filtered_df["Date"].dt.date >= start_date) &
    (filtered_df["Date"].dt.date <= end_date)
]

# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

# Experimental dashboard condition

# Fixed experimental condition
# We will change this value when creating each deployment.

GROUP = st.secrets["GROUP"]

if GROUP == "A":
    group = "A - Traditional"

elif GROUP == "B":
    group = "B - AI Forecast"

elif GROUP == "C":
    group = "C - AI Forecast with Explanation"

else:
    st.error("Invalid dashboard group.")
    st.stop()

# Load forecast only for Groups B and C
if GROUP in ["B", "C"]:
    forecast_df = pd.read_csv("sales_forecast.csv")
    forecast_df["Date"] = pd.to_datetime(forecast_df["Date"])


st.title("Business Intelligence Dashboard")

st.caption(
    "Retail Sales | Business Performance Analytics"
)

st.markdown("""
Analyze sales performance, revenue generation,
profit contribution and product trends using
interactive business intelligence tools.
""")

st.divider()

# ==========================================
# 5. HANDLE EMPTY DATA
# ==========================================

if filtered_df.empty:

    st.warning(
        "No data available for the selected filters. "
        "Please select at least one product and a valid date range."
    )

    st.stop()

# ==========================================
# 6. KPI CALCULATIONS
# ==========================================

total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_units = filtered_df["Units_Sold"].sum()
average_units = filtered_df["Units_Sold"].mean()

st.subheader("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.0f}",
    border=True
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}",
    border=True
)

col3.metric(
    "Total Units Sold",
    f"{total_units:,}",
    border=True
)

col4.metric(
    "Average Units Sold",
    f"{average_units:.2f}",
    border=True
)

st.divider()

# ==========================================
# 7. REVENUE BY PRODUCT
# ==========================================

st.subheader("Sales Performance Analysis")

product_revenue = (
    filtered_df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    product_revenue,
    x="Product",
    y="Revenue",
    color="Product",
    title="Revenue by Product",
    template="plotly_white",
    text_auto=True
)

fig1.update_layout(
    showlegend=False,
    yaxis_title="Revenue (₹)",
    xaxis_title="Product"
)

# ==========================================
# 8. MONTHLY REVENUE TREND
# ==========================================

monthly_revenue = (
    filtered_df.groupby("Date")["Revenue"]
    .sum()
    .reset_index()
)

fig2 = px.line(
    monthly_revenue,
    x="Date",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend",
    template="plotly_white"
)

fig2.update_layout(
    yaxis_title="Revenue (₹)",
    xaxis_title="Month"
)

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==========================================
# 9. PROFIT CONTRIBUTION BY PRODUCT
# ==========================================

st.subheader("Profit and Category Analysis")

product_profit = (
    filtered_df.groupby("Product")["Profit"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    product_profit,
    names="Product",
    values="Profit",
    title="Profit Contribution by Product",
    hole=0.4,
    template="plotly_white"
)

# ==========================================
# 10. CATEGORY-WISE REVENUE
# ==========================================

category_revenue = (
    filtered_df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

fig4 = px.bar(
    category_revenue,
    x="Category",
    y="Revenue",
    color="Category",
    title="Revenue by Product Category",
    text_auto=True,
    template="plotly_white"
)

fig4.update_layout(
    showlegend=False,
    yaxis_title="Revenue (₹)",
    xaxis_title="Category"
)

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(
        fig3,
        use_container_width=True
    )

with col4:
    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# ==========================================
# 11. BUSINESS INSIGHTS
# ==========================================

st.divider()

st.subheader("Business Insights")

best_product = (
    filtered_df.groupby("Product")["Revenue"]
    .sum()
    .idxmax()
)

best_category = (
    filtered_df.groupby("Category")["Revenue"]
    .sum()
    .idxmax()
)

st.info(
    f"{best_product} is the highest "
    "revenue-generating product in the selected data."
)

st.info(
    f"{best_category} is the highest "
    "revenue-generating category in the selected data."
)

# ==========================================
# 12. DETAILED SALES RECORDS
# ==========================================

st.divider()

st.subheader("Detailed Sales Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 13. DOWNLOAD FILTERED DATA
# ==========================================

csv_data = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Sales Data",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "Business Intelligence Dashboard | "
    "Retail Sales Analytics Project"
)


# AI Forecast Section
if group != "A - Traditional":

    st.divider()
    st.subheader("AI-Based Revenue Forecast")

    fig_forecast = px.line(
        forecast_df,
        x="Date",
        y="Predicted_Revenue",
        markers=True,
        title="Predicted Monthly Revenue",
        template="plotly_white"
    )

    fig_forecast.update_layout(
        yaxis_title="Predicted Revenue (₹)",
        xaxis_title="Month"
    )

    st.plotly_chart(
        fig_forecast,
        use_container_width=True
    )

    # Explanation shown only to Group C
    if group == "C - AI Forecast with Explanation":

        st.subheader("Understanding the Forecast")

        st.info("""
        The model predicts a gradual increase in monthly revenue
        over the three forecasted months.

        This prediction is based on the historical revenue trend
        in the dataset. Linear Regression identifies the overall
        relationship between time and revenue and uses that trend
        to estimate future values.

        These are estimates, not guaranteed sales results.
        """)



st.success("Dashboard loaded successfully!")
