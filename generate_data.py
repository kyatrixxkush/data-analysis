"""
Dataset Generator
Creates a realistic sample sales dataset for analysis.
"""

import csv
import random
from datetime import datetime, timedelta

random.seed(42)

products = ["Laptop", "Phone", "Tablet", "Headphones", "Keyboard", "Mouse", "Monitor", "Webcam"]
categories = {"Laptop": "Computers", "Phone": "Mobile", "Tablet": "Mobile",
              "Headphones": "Audio", "Keyboard": "Accessories",
              "Mouse": "Accessories", "Monitor": "Computers", "Webcam": "Accessories"}
regions = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"]
prices = {"Laptop": 85000, "Phone": 45000, "Tablet": 35000, "Headphones": 8000,
          "Keyboard": 3500, "Mouse": 2000, "Monitor": 25000, "Webcam": 5000}

rows = []
start_date = datetime(2023, 1, 1)

for i in range(1, 501):
    product = random.choice(products)
    quantity = random.randint(1, 10)
    price = prices[product] * random.uniform(0.9, 1.1)
    date = start_date + timedelta(days=random.randint(0, 364))
    rows.append({
        "order_id": f"ORD{i:04d}",
        "date": date.strftime("%Y-%m-%d"),
        "product": product,
        "category": categories[product],
        "region": random.choice(regions),
        "quantity": quantity,
        "unit_price": round(price, 2),
        "total_sales": round(price * quantity, 2),
        "customer_age": random.randint(18, 65),
        "rating": round(random.uniform(2.5, 5.0), 1)
    })

with open("data/sales_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"✅ Generated {len(rows)} records → data/sales_data.csv")
