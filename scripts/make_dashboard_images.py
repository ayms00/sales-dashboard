"""
Builds a set of chart images from the cleaned data so the README has
real visuals to show, similar to what the Power BI dashboard displays.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

plt.rcParams.update({
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

COLOR_PRIMARY = "#2E5EAA"
COLOR_ACCENT = "#F2A93B"
COLORS = ["#2E5EAA", "#4C8BF5", "#7FB3F5", "#F2A93B", "#F26B3B", "#6BC1A3"]

df = pd.read_csv("data/cleaned_sales_data.csv", parse_dates=["OrderDate"])
df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)

# 1. Monthly sales trend
monthly = df.groupby("Month")["TotalSales"].sum()
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(monthly.index, monthly.values, color=COLOR_PRIMARY, linewidth=2.5, marker="o", markersize=4)
ax.fill_between(range(len(monthly)), monthly.values, color=COLOR_PRIMARY, alpha=0.08)
ax.set_title("Monthly Sales Trend", fontsize=14, fontweight="bold", loc="left")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.set_xticks(range(0, len(monthly), 3))
ax.set_xticklabels(monthly.index[::3], rotation=0)
plt.tight_layout()
plt.savefig("images/monthly_sales_trend.png", dpi=150)
plt.close()

# 2. Top 5 products by revenue
top_products = df.groupby("Product")["TotalSales"].sum().sort_values(ascending=False).head(5)
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(top_products.index[::-1], top_products.values[::-1], color=COLOR_PRIMARY)
ax.set_title("Top 5 Products by Revenue", fontsize=14, fontweight="bold", loc="left")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
for bar in bars:
    width = bar.get_width()
    ax.text(width * 1.01, bar.get_y() + bar.get_height()/2, f"${width/1000:.0f}K",
            va="center", fontsize=10)
plt.tight_layout()
plt.savefig("images/top_products.png", dpi=150)
plt.close()

# 3. Sales by region
region_sales = df[df["Region"] != "Unknown"].groupby("Region")["TotalSales"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(region_sales.index, region_sales.values, color=COLORS[:len(region_sales)])
ax.set_title("Sales by Region", fontsize=14, fontweight="bold", loc="left")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
plt.tight_layout()
plt.savefig("images/sales_by_region.png", dpi=150)
plt.close()

# 4. Customer segment mix (donut)
segment_sales = df[df["CustomerSegment"] != "Unclassified"].groupby("CustomerSegment")["TotalSales"].sum()
fig, ax = plt.subplots(figsize=(6, 5))
wedges, texts, autotexts = ax.pie(
    segment_sales.values, labels=segment_sales.index, autopct="%1.0f%%",
    startangle=90, colors=COLORS[:len(segment_sales)],
    wedgeprops=dict(width=0.4)
)
ax.set_title("Revenue by Customer Segment", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("images/customer_segment_mix.png", dpi=150)
plt.close()

# 5. Sales rep performance
rep_sales = df[df["SalesRep"] != "Unassigned"].groupby("SalesRep")["TotalSales"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(rep_sales.index[::-1], rep_sales.values[::-1], color=COLOR_ACCENT)
ax.set_title("Sales by Rep", fontsize=14, fontweight="bold", loc="left")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
plt.tight_layout()
plt.savefig("images/sales_by_rep.png", dpi=150)
plt.close()

# 6. KPI summary card (simple text-based image mimicking dashboard header tiles)
total_revenue = df["TotalSales"].sum()
total_orders = df["OrderID"].nunique()
unique_customers = df["CustomerID"].nunique()
avg_order_value = total_revenue / total_orders

fig, axes = plt.subplots(1, 4, figsize=(11, 2.5))
kpis = [
    ("Total Revenue", f"${total_revenue/1_000_000:.2f}M"),
    ("Total Orders", f"{total_orders:,}"),
    ("Unique Customers", f"{unique_customers:,}"),
    ("Avg Order Value", f"${avg_order_value:,.0f}"),
]
for ax, (label, value) in zip(axes, kpis):
    ax.axis("off")
    ax.text(0.5, 0.65, value, ha="center", va="center", fontsize=20, fontweight="bold", color=COLOR_PRIMARY)
    ax.text(0.5, 0.25, label, ha="center", va="center", fontsize=11, color="#555555")
    ax.add_patch(plt.Rectangle((0.03, 0.05), 0.94, 0.9, fill=False, edgecolor="#DDDDDD", linewidth=1.5, transform=ax.transAxes))
plt.tight_layout()
plt.savefig("images/kpi_summary.png", dpi=150)
plt.close()

print("Saved 6 images to images/")
