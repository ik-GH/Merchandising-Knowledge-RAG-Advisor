
import pandas as pd

# Load product catalogue
file_path = "data/raw/product_catalogue.csv"

df = pd.read_csv(file_path)

print("PRODUCT CATALOGUE")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nProduct Categories:")
print(df["category"].value_counts())

print("\nTotal Product Value:")
print((df["price"] * df["stock_quantity"]).sum())