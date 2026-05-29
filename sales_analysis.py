import pandas as pd

# Load CSV file
df = pd.read_csv("C:/Terraform/TRUPTI/The  developer arena/week3-sales-data-analysis/sales_data.csv")

# Show first 5 rows
print("First 5 Rows")
print(df.head())

# Show shape of dataset
print("\nShape of Dataset")
print(df.shape)

# Show column names
print("\nColumn Names")
print(df.columns)

# Show data types
print("\nData Types")
print(df.dtypes)

# Metric 1: Total Sales
total_sales = df["Total_Sales"].sum()

# Metric 2: Average Sales
average_sales = df["Total_Sales"].mean()

# Metric 3: Highest Sale
highest_sale = df["Total_Sales"].max()

# Print report
print("\nSales Report")

print("Total Sales =", total_sales)
print("Average Sales =", average_sales)
print("Highest Sale =", highest_sale)