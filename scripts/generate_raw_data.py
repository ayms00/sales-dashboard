"""
Generates a synthetic raw sales dataset with realistic messiness:
- duplicate rows
- missing values
- inconsistent text casing
- inconsistent date formats
- a few negative/zero quantities (data entry errors)

This raw file is what the cleaning script (clean_and_analyze.py) works on.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

N_RECORDS = 12000

products = [
    ("Wireless Mouse", "Electronics", 19.99),
    ("Mechanical Keyboard", "Electronics", 79.99),
    ("USB-C Hub", "Electronics", 34.99),
    ("Office Chair", "Furniture", 189.99),
    ("Standing Desk", "Furniture", 349.99),
    ("Desk Lamp", "Furniture", 24.99),
    ("Notebook Set", "Stationery", 8.99),
    ("Ballpoint Pens (12pk)", "Stationery", 5.99),
    ("Whiteboard", "Stationery", 45.99),
    ("Bluetooth Speaker", "Electronics", 59.99),
    ("Webcam HD", "Electronics", 44.99),
    ("Monitor Stand", "Furniture", 29.99),
]

regions = ["North", "South", "East", "West", "Central"]
sales_reps = ["J. Patel", "M. Chen", "A. Silva", "R. Khan", "L. Novak", "T. Brooks"]
segments = ["Retail", "Wholesale", "Online"]

rows = []
start_date = datetime(2023, 1, 1)

for i in range(N_RECORDS):
    product, category, unit_price = random.choice(products)
    order_id = f"ORD-{10000 + i}"
    customer_id = f"CUST-{random.randint(1000, 1799)}"
    qty = random.randint(1, 15)

    # inject some messy data entry errors
    if random.random() < 0.01:
        qty = random.choice([-1, 0])

    order_date = start_date + timedelta(days=random.randint(0, 730))

    # mix up date formats to mimic manual spreadsheet entry
    date_format_choice = random.choice(["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"])
    order_date_str = order_date.strftime(date_format_choice)

    region = random.choice(regions)
    rep = random.choice(sales_reps)
    segment = random.choice(segments)

    # inconsistent casing here and there
    if random.random() < 0.15:
        product_field = product.upper()
    elif random.random() < 0.30:
        product_field = product.lower()
    else:
        product_field = product

    total_sales = round(qty * unit_price, 2)

    row = {
        "OrderID": order_id,
        "CustomerID": customer_id,
        "Product": product_field,
        "Category": category,
        "Quantity": qty,
        "UnitPrice": unit_price,
        "TotalSales": total_sales,
        "OrderDate": order_date_str,
        "Region": region,
        "SalesRep": rep,
        "CustomerSegment": segment,
    }
    rows.append(row)

df = pd.DataFrame(rows)

# introduce missing values in a few columns
for col in ["Region", "SalesRep", "CustomerSegment"]:
    missing_idx = df.sample(frac=0.02, random_state=1).index
    df.loc[missing_idx, col] = np.nan

# introduce ~1.5% duplicate rows
dupes = df.sample(frac=0.015, random_state=2)
df = pd.concat([df, dupes], ignore_index=True)

df = df.sample(frac=1, random_state=3).reset_index(drop=True)

df.to_csv("data/raw_sales_data.csv", index=False)
print(f"Saved {len(df)} rows to data/raw_sales_data.csv")
