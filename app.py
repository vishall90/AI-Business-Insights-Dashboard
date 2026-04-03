import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from openai import OpenAI

# -------------------------------
# 🔥 UI CONFIG (Upgrade 3)
# -------------------------------
st.set_page_config(page_title="AI Dashboard", layout="wide")

# 🔑 OpenAI Client
client = OpenAI(api_key="YOUR_API_KEY")

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv("data/sales.csv", encoding='latin1')
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

st.title("📊 AI Business Insights Dashboard")

# -------------------------------
# 🔥 FILTERS (Upgrade 1)
# -------------------------------
st.sidebar.header("Filters")

region = st.sidebar.selectbox("Select Region", ["All"] + list(df["Region"].unique()))
category = st.sidebar.selectbox("Select Category", ["All"] + list(df["Category"].unique()))

filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == region]

if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

# -------------------------------
# 🔥 KPI METRICS (Upgrade 2)
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("Total Customers", filtered_df["Customer Name"].nunique())
col3.metric("Total Orders", filtered_df["Order ID"].nunique())

st.divider()

# -------------------------------
# Top Customers
# -------------------------------
st.subheader("Top 5 Customers")
top_customers = filtered_df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(5)
st.write(top_customers)

# -------------------------------
# Category Sales
# -------------------------------
st.subheader("Sales by Category")
category_sales = filtered_df.groupby("Category")["Sales"].sum()

fig1, ax1 = plt.subplots()
category_sales.plot(kind='bar', ax=ax1)
st.pyplot(fig1)

# -------------------------------
# Region Sales
# -------------------------------
st.subheader("Region-wise Sales")
region_sales = filtered_df.groupby("Region")["Sales"].sum()

fig2, ax2 = plt.subplots()
region_sales.plot(kind='bar', ax=ax2)
st.pyplot(fig2)

# -------------------------------
# Monthly Trend
# -------------------------------
st.subheader("Monthly Sales Trend")
monthly_sales = filtered_df.resample('ME', on='Order Date')["Sales"].sum()

fig3, ax3 = plt.subplots()
monthly_sales.plot(ax=ax3)
st.pyplot(fig3)

# -------------------------------
# 🤖 AI INSIGHTS
# -------------------------------
st.subheader("🤖 AI Insights")

if st.button("Generate AI Insights"):

    try:
        summary = f"""
        Top Customers:
        {top_customers.to_string()}

        Category Sales:
        {category_sales.to_string()}

        Region Sales:
        {region_sales.to_string()}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a business analyst."},
                {"role": "user", "content": f"Analyze this data and give business insights:\n{summary}"}
            ]
        )

        st.write(response.choices[0].message.content)

    except Exception:
        st.error("⚠️ AI service not available. Check API key or billing.")