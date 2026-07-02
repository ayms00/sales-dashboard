"""
Cleans the raw sales export and pulls out the numbers that matter for
the dashboard: monthly trend, top products, regional performance, and
customer segment mix.

Run this after generate_raw_data.py (or point RAW_PATH at your own export).
"""

import pandas as pd
import numpy as np

RAW_PATH = "data/raw_sales_data.csv"
CLEAN_PATH = "data/cleaned_sales_data.csv"

df = pd.read_csv(RAW_PATH)
rows_before = len(df)

# 1. Drop exact duplicate rows (common in exports pulled from multiple systems)
df = df.drop_duplicates()

# 2. Standardize text fields so "mouse", "Mouse", "MOUSE" don't get counted separately
df["Product"] = df["Product"].str.strip().str.title()
df["Region"] = df["Region"].str.strip().str.title()
df["SalesRep"] = df["SalesRep"].str.strip()
df["CustomerSegment"] = df["CustomerSegment"].str.strip().str.title()

# 3. Parse dates that came in three different formats
df["OrderDate"] = pd.to_datetime(df["OrderDate"], format="mixed", dayfirst=False)

# 4. Drop rows with invalid quantities (data entry mistakes, e.g. 0 or negative)
df = df[df["Quantity"] > 0]

# 5. Fill missing categorical values instead of dropping the whole row
df["Region"] = df["Region"].fillna("Unknown")
df["SalesRep"] = df["SalesRep"].fillna("Unassigned")
df["CustomerSegment"] = df["CustomerSegment"].fillna("Unclassified")

# 6. Recalculate TotalSales to make sure it's always consistent with Qty * Price
df["TotalSales"] = (df["Quantity"] * df["UnitPrice"]).round(2)

rows_after = len(df)
removed_pct = round((rows_before - rows_after) / rows_before * 100, 2)

df.to_csv(CLEAN_PATH, index=False)

print(f"Raw rows:     {rows_before}")
print(f"Clean rows:   {rows_after}")
print(f"Rows removed: {rows_before - rows_after} ({removed_pct}%)")
print(f"Saved cleaned file to {CLEAN_PATH}\n")

# ---- KPI summary used to build the Power BI dashboard ----
df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["TotalSales"].sum().round(2)
top_products = df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(5).round(2)
sales_by_region = df.groupby("Region")["TotalSales"].sum().sort_values(ascending=False).round(2)
sales_by_rep = df.groupby("SalesRep")["TotalSales"].sum().sort_values(ascending=False).round(2)
segment_mix = df.groupby("CustomerSegment")["TotalSales"].sum().round(2)

print("Monthly sales:\n", monthly_sales, "\n")
print("Top 5 products:\n", top_products, "\n")
print("Sales by region:\n", sales_by_region, "\n")
print("Sales by rep:\n", sales_by_rep, "\n")
print("Customer segment mix:\n", segment_mix, "\n")

print(f"Total revenue: ${df['TotalSales'].sum():,.2f}")
print(f"Total orders:  {df['OrderID'].nunique():,}")
print(f"Unique customers: {df['CustomerID'].nunique():,}")
