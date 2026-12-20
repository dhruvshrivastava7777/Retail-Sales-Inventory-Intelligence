
import pandas as pd
from pathlib import Path

# Load cleaned dataset
project_dir = Path(__file__).resolve().parent.parent
file_path = project_dir / "data" / "processed" / "cleaned_retail_data.csv"

df = pd.read_csv(file_path, parse_dates=["date"])

# Create estimated sales revenue
df["estimated_revenue"] = (
    df["units_sold"] * df["price"] * (1 - df["discount"] / 100)
)

print("\n===== RETAIL SALES ANALYSIS =====")

# 1. Overall KPIs
print("\nTotal Units Sold:", df["units_sold"].sum())
print("Estimated Revenue:", round(df["estimated_revenue"].sum(), 2))
print("Average Inventory Level:", round(df["inventory_level"].mean(), 2))

# 2. Category performance
print("\nSales by Category:")
print(
    df.groupby("category")["estimated_revenue"]
    .sum()
    .sort_values(ascending=False)
)

# 3. Regional performance
print("\nSales by Region:")
print(
    df.groupby("region")["estimated_revenue"]
    .sum()
    .sort_values(ascending=False)
)

# 4. Top 10 products
print("\nTop 10 Products by Units Sold:")
print(
    df.groupby("product_id")["units_sold"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 5. Inventory analysis
print("\nAverage Inventory by Category:")
print(
    df.groupby("category")["inventory_level"]
    .mean()
    .sort_values(ascending=False)
)

print("\nEDA completed successfully!")
