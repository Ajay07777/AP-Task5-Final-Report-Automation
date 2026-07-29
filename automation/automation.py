# =====================================================
# Task 5: Final Report, Automation & Presentation
# ApexPlanet Internship
# Author: Ajay Kumar Giri
# =====================================================

import pandas as pd

print("=" * 50)
print("TASK 5 AUTOMATION PIPELINE")
print("=" * 50)

# ---------------------------------------
# Load Raw Dataset
# ---------------------------------------
df = pd.read_csv("data/raw/ecommerce_dataset.csv")
print("✅ Raw dataset loaded successfully!")

# ---------------------------------------
# Data Verification
# ---------------------------------------
print("\nChecking Missing Values...")
print(df.isnull().sum())

print("\nChecking Duplicate Rows...")
print("Duplicate Rows:", df.duplicated().sum())

# ---------------------------------------
# Save Cleaned Dataset
# ---------------------------------------
df.to_csv("data/cleaned/ecommerce_dataset_cleaned.csv", index=False)
print("\n✅ Cleaned dataset saved successfully!")

# ---------------------------------------
# Calculate KPIs
# ---------------------------------------
df["total_sales"] = df["price"] * df["units_sold"]

total_sales = df["total_sales"].sum()
total_products = df["product_id"].nunique()
average_rating = df["rating"].mean()
average_price = df["price"].mean()
total_units_sold = df["units_sold"].sum()
products_in_stock = df["in_stock"].sum()

# ---------------------------------------
# Create KPI DataFrame
# ---------------------------------------
kpi_df = pd.DataFrame({
    "KPI": [
        "Total Sales",
        "Total Products",
        "Average Rating",
        "Average Price",
        "Total Units Sold",
        "Products In Stock"
    ],
    "Value": [
        total_sales,
        total_products,
        round(average_rating, 2),
        round(average_price, 2),
        total_units_sold,
        products_in_stock
    ]
})

# ---------------------------------------
# Export KPI Report
# ---------------------------------------
kpi_df.to_excel("output/kpi_report.xlsx", index=False)

print("\n✅ KPI Report exported successfully!")

print("\n" + "=" * 50)
print("AUTOMATION COMPLETED SUCCESSFULLY")
print("=" * 50)