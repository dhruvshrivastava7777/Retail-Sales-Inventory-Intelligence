import pandas as pd

df = pd.read_csv("data/raw/retail_store_inventory.csv")

print("Total Rows and Columns:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nFirst 5 Rows:")
print(df.head())