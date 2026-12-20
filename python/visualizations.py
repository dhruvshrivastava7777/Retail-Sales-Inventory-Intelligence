
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
project_dir = Path(__file__).resolve().parent.parent
data_path = project_dir / "data" / "processed" / "cleaned_retail_data.csv"
output_dir = project_dir / "reports"

output_dir.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(data_path, parse_dates=["date"])

# Check discount scale before calculating revenue
assert df["discount"].between(0, 100).all(), "Check discount values"

df["estimated_revenue"] = (
    df["units_sold"] * df["price"] * (1 - df["discount"] / 100)
)

# Chart 1: Revenue by Category
category_sales = (
    df.groupby("category")["estimated_revenue"]
    .sum()
    .sort_values()
)

plt.figure(figsize=(10, 6))
category_sales.plot(kind="barh")
plt.title("Estimated Revenue by Product Category")
plt.xlabel("Estimated Revenue")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(output_dir / "category_revenue.png", dpi=300)
plt.close()

# Chart 2: Revenue by Region
region_sales = (
    df.groupby("region")["estimated_revenue"]
    .sum()
    .sort_values()
)

plt.figure(figsize=(9, 5))
region_sales.plot(kind="bar")
plt.title("Estimated Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Estimated Revenue")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_dir / "regional_revenue.png", dpi=300)
plt.close()

# Chart 3: Monthly Sales Trend
monthly_sales = (
    df.set_index("date")["estimated_revenue"]
    .resample("MS")
    .sum()
)

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Estimated Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Estimated Revenue")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "monthly_sales_trend.png", dpi=300)
plt.close()

print("All 3 visualizations saved successfully!")
print("Location:", output_dir)
print("Discount range:", df["discount"].min(), "to", df["discount"].max())
