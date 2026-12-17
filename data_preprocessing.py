
import pandas as pd

print("AML PROJECT - DATA PREPROCESSING")

# Load required columns only
columns = [
    "Timestamp",
    "From Bank",
    "To Bank",
    "Amount Received",
    "Receiving Currency",
    "Amount Paid",
    "Payment Currency",
    "Payment Format",
    "Is Laundering"
]

df = pd.read_csv(
    "dataset/HI-Small_Trans (1).csv",
    usecols=columns
)

print("\nOriginal Dataset Shape:")
print(df.shape)

# Convert timestamp
df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    errors="coerce"
)

# Extract useful time features
df["Hour"] = df["Timestamp"].dt.hour
df["Day"] = df["Timestamp"].dt.day
df["Month"] = df["Timestamp"].dt.month
df["Day_of_Week"] = df["Timestamp"].dt.dayofweek

# Remove original timestamp
df.drop(columns=["Timestamp"], inplace=True)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove rows with missing values
df.dropna(inplace=True)

# Separate features and target
X = df.drop(columns=["Is Laundering"])
y = df["Is Laundering"]

print("\nFeature Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)

print("\nTarget Distribution:")
print(y.value_counts())

# Save preprocessed data
df.to_csv(
    "dataset/aml_preprocessed.csv",
    index=False
)

print("\nPreprocessing Completed Successfully!")
