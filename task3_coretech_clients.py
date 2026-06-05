import pandas as pd

df = pd.read_csv(r"C:\Users\HP\OneDrive\Documents\coretech_clients.csv")

# Display first 5 rows
print("FIRST 5 ROWS")
print(df.head())

# Total rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Dataset information
print("\nDATASET INFO")
print(df.info())

# Statistical summary
print("\nDESCRIBE SUMMARY")
print(df.describe())
input("\nPress Enter to close...")