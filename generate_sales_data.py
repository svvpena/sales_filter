import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Settings
src_path="C:\\Users\\admin\\Documents\\VSCode\\Python\\Data Engineer\\"
num_rows = 99990
regions = ["North", "South", "East", "West", " north ", "WEST", None]
products = ["Laptop", "Tablet", "Smartphone", "Monitor", "Keyboard", "Mouse", "Headphones", "Camera"]
salespeople = ["John Doe", "Jane Smith", "Carlos Reyes", "Mika Tan", "Ali Hassan", "Sara Lim", "David Cruz", "Anna Lopez", "john doe "]

start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

def random_date():
    return start_date + timedelta(days=random.randint(0, 364))

data = []
for i in range(1, num_rows + 1):
    region = random.choice(regions)
    product = random.choice(products)
    salesperson = random.choice(salespeople)
    quantity = random.choice([random.randint(1, 10), "five", 999]) if random.random() < 0.05 else random.randint(1, 10)
    unit_price = random.choice([
        round(random.uniform(20, 1500), 2),
        "1,200",  # Wrong format
        None
    ]) if random.random() < 0.03 else round(random.uniform(20, 1500), 2)
    discount = random.choice([round(random.uniform(0, 0.3), 2), None]) if random.random() < 0.1 else round(random.uniform(0, 0.25), 2)
    
    try:
        total_sale = round(float(str(unit_price).replace(",", "")) * float(quantity) * (1 - float(discount)), 2)
    except Exception:
        total_sale = None
    
    # Introduce some invalid dates
    if random.random() < 0.02:
        order_date = "2024-13-40"
    else:
        order_date = random_date().strftime("%Y-%m-%d")
    
    data.append([
        f"ORD-{1000 + random.randint(1, num_rows)}" if random.random() < 0.03 else f"ORD-{1000 + i}",  # Duplicate ID chance
        order_date,
        region,
        salesperson,
        product,
        quantity,
        unit_price,
        discount,
        total_sale
    ])

columns = ["order_id", "order_date", "region", "salesperson", "product",
           "quantity", "unit_price", "discount", "total_sale"]

df = pd.DataFrame(data, columns=columns)

# Add duplicate rows deliberately
df = pd.concat([df, df.sample(10, replace=False)], ignore_index=True)

df.to_csv(f"{src_path}sales_dirty.csv", index=False)

print("⚠️ sales_dirty.csv generated with", len(df), "rows and intentional data issues!")
