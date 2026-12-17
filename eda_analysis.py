
import pandas as pd

print("AML PROJECT - FULL DATASET ANALYSIS")

# Load the complete dataset
df = pd.read_csv("dataset/HI-Small_Trans (1).csv")

print("\nTotal Dataset Shape:")
print(df.shape)

print("\nLaundering Distribution:")
print(df["Is Laundering"].value_counts())

print("\nLaundering Percentages:")
print(df["Is Laundering"].value_counts(normalize=True) * 100)

print("\nTotal Laundering Transactions:")
print(df["Is Laundering"].sum())

print("\nFull Dataset Analysis Completed!")

