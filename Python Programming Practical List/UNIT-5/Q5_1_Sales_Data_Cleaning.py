# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Stationery", "Pen", 10, 20],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 1, 1000],
    [1004, "2026-01-04", "West", "Furniture", "Chair", 2, 2500],
    [1005, "2026-01-05", "North", "Stationery", "Notebook", 5, 100],
    [1006, "2026-01-06", "South", "Electronics", "Monitor", 1, 8000],
    [1007, "2026-01-07", "East", "Furniture", "Desk", 1, 5000],
    [1008, "2026-01-08", "West", "Electronics", "Mouse", np.nan, 500],
    [1009, "2026-01-09", "North", "Stationery", "Pen", 20, np.nan],
    [1010, "2026-01-10", "South", "Furniture", "Chair", 1, 2500],
    [1011, "2026-01-11", "East", "Electronics", "Keyboard", 3, 1000],
    [1012, "2026-01-12", "West", "Stationery", "Notebook", 4, 100],
    [1013, "2026-01-13", "North", "Electronics", "Monitor", 1, 8000],
    [1014, "2026-01-14", "South", "Furniture", "Desk", 2, 5000],
    [1015, "2026-01-15", "East", "Stationery", "Pen", 15, 20],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add two duplicate rows.

print("Original data:\n", df)
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned data:\n", df)
print("\nloc example:\n", df.loc[df["Region"] == "North"])
print("\niloc example:\n", df.iloc[:5, :])
print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
