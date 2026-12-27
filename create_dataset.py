
import pandas as pd
import numpy as np

# Make results reproducible
np.random.seed(42)

# Products and their details
products = {
    "Laptop": {
        "category": "Electronics",
        "price": 40000,
        "margin": 0.15,
        "base_sales": 20
    },
    "Mobile": {
        "category": "Electronics",
        "price": 15000,
        "margin": 0.12,
        "base_sales": 35
    },
    "Headphones": {
        "category": "Accessories",
        "price": 2000,
        "margin": 0.20,
        "base_sales": 50
    },
    "Keyboard": {
        "category": "Accessories",
        "price": 1500,
        "margin": 0.18,
        "base_sales": 30
    }
}

# Generate 24 months of data
months = pd.date_range(
    start="2024-01-01",
    periods=24,
    freq="MS"
)

records = []

for month_index, month in enumerate(months):

    for product, details in products.items():

        # Gradually increasing sales with some variation
        trend = 1 + (month_index * 0.015)
        variation = np.random.uniform(0.85, 1.15)

        units = int(
            details["base_sales"] * trend * variation
        )

        revenue = units * details["price"]
        profit = revenue * details["margin"]

        stock = max(
            10,
            150 - units + np.random.randint(-10, 11)
        )

        records.append({
            "Date": month,
            "Product": product,
            "Category": details["category"],
            "Units_Sold": units,
            "Revenue": revenue,
            "Profit": round(profit, 2),
            "Stock": stock
        })

# Create DataFrame
df = pd.DataFrame(records)

# Save dataset
df.to_csv("sales_data.csv", index=False)

print("Dataset created successfully!")
print("\nFirst five rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nDataset information:")
print(df.info())

print("\nTotal revenue:", df["Revenue"].sum())
print("Total profit:", df["Profit"].sum())
print("Total units sold:", df["Units_Sold"].sum())
