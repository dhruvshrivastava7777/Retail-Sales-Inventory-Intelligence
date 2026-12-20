
import pandas as pd
from pathlib import Path

# Project paths
project_dir = Path(__file__).resolve().parent.parent
input_file = project_dir / "data" / "raw" / "retail_store_inventory.csv"
output_file = project_dir / "data" / "processed" / "cleaned_retail_data.csv"

# Load dataset
df = pd.read_csv(input_file)

print("Original shape:", df.shape)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Remove exact duplicates
df = df.drop_duplicates()

# Convert Date column
df["Date"] = pd.to_datetime(
    df["Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Check invalid dates
print("\nInvalid dates:", df["Date"].isna().sum())

# Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("/", "_", regex=False)
)

# Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("\nCleaned shape:", df.shape)
print("Cleaned dataset saved successfully!")
