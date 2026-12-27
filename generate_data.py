import random
import sqlite3
from datetime import date, timedelta

import pandas as pd

random.seed(42)

products = {
    "Handbags": [85, 120, 160, 220],
    "Apparel": [35, 55, 75, 95],
    "Shoes": [65, 90, 125, 150],
    "Accessories": [20, 35, 45, 60],
    "Beauty": [18, 28, 40, 55],
}

countries = ["United States", "Canada", "UK", "India"]
start = date(2025, 1, 1)
rows = []

for i in range(10000):
    category = random.choice(list(products))
    price = random.choice(products[category])
    quantity = random.randint(1, 3)

    rows.append({
        "order_id": f"ORD{i + 1:05}",
        "customer_id": f"C{random.randint(1, 2500):04}",
        "date": (start + timedelta(days=random.randint(0, 364))).isoformat(),
        "category": category,
        "country": random.choices(countries, weights=[55, 15, 20, 10])[0],
        "quantity": quantity,
        "unit_price": price,
        "revenue": quantity * price,
    })

df = pd.DataFrame(rows)
df.to_csv("fashion_sales.csv", index=False)

with sqlite3.connect("retail.db") as conn:
    df.to_sql("sales", conn, if_exists="replace", index=False)

print("Created 10,000 synthetic sales records.")