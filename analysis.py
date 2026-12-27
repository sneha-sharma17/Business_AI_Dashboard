
import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data.csv")

# Display first five rows
print("FIRST FIVE RECORDS")
print(df.head())

# Total revenue
print("\nTOTAL REVENUE")
print(df["Revenue"].sum())

# Revenue by product
print("\nREVENUE BY PRODUCT")
print(df.groupby("Product")["Revenue"].sum())

# Average units sold
print("\nAVERAGE UNITS SOLD")
print(df["Units_Sold"].mean())

# Profit by product
print("\nPROFIT BY PRODUCT")
print(df.groupby("Product")["Profit"].sum())
