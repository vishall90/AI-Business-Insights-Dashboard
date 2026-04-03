import pandas as pd

# Load dataset
df = pd.read_csv("data/sales.csv", encoding='latin1')

# ✅ FIXED DATE CONVERSION
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Top customers
top_customers = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(5)
print("\nTop 5 Customers:\n", top_customers)

# Category sales
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nSales by Category:\n", category_sales)

# Region sales
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nRegion-wise Sales:\n", region_sales)

# Monthly trend
monthly_sales = df.resample('ME', on='Order Date')["Sales"].sum()
print("\nMonthly Sales Trend:\n", monthly_sales.head())