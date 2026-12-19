# Name: <Your Name> | Roll No: <Your Roll No> | Unit 5 | Q5.1
# End-to-End Sales Data Cleaning & Aggregation
import pandas as pd
import numpy as np

data = {
    "Order_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 15, 7],
    "Date": pd.date_range("2026-01-01", periods=15).tolist() + [pd.Timestamp("2026-01-15"), pd.Timestamp("2026-01-07")],
    "Region": ["North", "South", "East", "West", "North", "South", "East", np.nan, "North", "South", "East", "West", "North", "South", "East", "East", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", np.nan, "Electronics", "Grocery", "Clothing", "Electronics", "Grocery", "Clothing", "Electronics", "Grocery", "Clothing", "Clothing", "Electronics"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Rice", "TV", "Oil", "Shirt", "Tablet", "Wheat", "Jacket", "Phone", "Oil", "Jeans", "Jeans", "TV"],
    "Units_Sold": [5, 10, 20, 2, 8, 15, np.nan, 12, 9, 4, 25, 6, 7, 11, 5, 5, np.nan],
    "Unit_Price": [15000, 800, 50, 60000, 1500, 50, 30000, 120, 800, np.nan, 40, 2500, 15000, 120, 1500, 1500, 30000],
}
df = pd.DataFrame(data)
print("RAW DATA:\n", df)
print("\nMissing values:\n", df.isna().sum())

# Remove duplicates
df = df.drop_duplicates()
print("\nRows after removing duplicates:", len(df))

# Impute: median for numbers, mode for text
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# loc / iloc filtering
print("\nHigh-value orders (loc):\n", df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):\n", df.iloc[:3, :4])

# Grouped summaries
print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe())
