
import pandas as pd

print("AML PROJECT - DATASET LOADING")

# Load the first 1000 rows for initial testing
df = pd.read_csv("dataset/HI-Small_Trans (1).csv", nrows=1000)

# Display first 5 records
print("\nFirst 5 Transactions:")
print(df.head())

# Display dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Display dataset information
print("\nDataset Information:")
df.info()

print("\nDataset loaded successfully!")
