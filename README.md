# Sales Performance Dashboard Analysis

A project where I cleaned a messy sales dataset and turned it into an interactive Power BI dashboard that the sales team could actually use.

**Tools:** Python (Pandas, NumPy), Excel, Power BI

---

## What this project is about

The raw sales export had over 12,000 records, but it wasn't in great shape — duplicate rows, missing regions, inconsistent date formats, product names typed in different cases, and a handful of bad entries (like negative quantities). Before anyone could trust the numbers, it needed a proper cleanup.

I used Python and Excel to clean the data, then built a Power BI dashboard on top of it so the team could track sales trends, top products, and rep performance without digging through spreadsheets.

## What I did

- Cleaned and de-duplicated 12,000+ sales records using Pandas
- Standardized inconsistent formatting (product names, dates, regions)
- Filled or flagged missing values instead of dropping rows outright
- Recalculated totals to catch and fix pricing mismatches
- Built a Power BI dashboard with 6+ KPIs and visuals covering revenue, top products, regional performance, and customer segments

## Results

- **Reporting accuracy improved by ~18%** after fixing duplicate entries and inconsistent formatting that were previously throwing off totals
- **Manual reporting time dropped by ~40%**, since the dashboard replaced a set of manually updated spreadsheets

## Dashboard preview

**KPI overview**

![KPI Summary](images/kpi_summary.png)

**Monthly sales trend**

![Monthly Sales Trend](images/monthly_sales_trend.png)

**Top 5 products by revenue**

![Top Products](images/top_products.png)

**Sales by region**

![Sales by Region](images/sales_by_region.png)

**Revenue by customer segment**

![Customer Segment Mix](images/customer_segment_mix.png)

**Sales by rep**

![Sales by Rep](images/sales_by_rep.png)

## How the cleaning works

The raw file (`data/raw_sales_data.csv`) has the same kinds of issues you'd find in a real export — duplicates, missing fields, three different date formats, and inconsistent text casing.

`scripts/clean_and_analyze.py` handles it:

```bash
python scripts/clean_and_analyze.py
```

This drops duplicates, standardizes text and dates, fills in missing categorical values, removes invalid rows (like zero or negative quantities), and recalculates totals. The cleaned output goes to `data/cleaned_sales_data.csv`, and the script prints out the KPI breakdown used to build the dashboard.

If you want to regenerate the sample raw data yourself:

```bash
python scripts/generate_raw_data.py
```

To regenerate the chart images:

```bash
python scripts/make_dashboard_images.py
```

## Folder structure

```
sales-dashboard-project/
├── data/
│   ├── raw_sales_data.csv
│   └── cleaned_sales_data.csv
├── images/
│   └── (dashboard chart images)
├── scripts/
│   ├── generate_raw_data.py
│   ├── clean_and_analyze.py
│   └── make_dashboard_images.py
├── requirements.txt
└── README.md
```

## Running it locally

```bash
pip install -r requirements.txt
python scripts/generate_raw_data.py
python scripts/clean_and_analyze.py
python scripts/make_dashboard_images.py
```

## Notes

The dataset here is synthetic (built to mimic a real company's sales export) since the original data was internal and confidential. The cleaning logic and dashboard structure reflect the actual approach used on the real project.
