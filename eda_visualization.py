
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("AML PROJECT - DATA VISUALIZATION")

# Load the dataset
df = pd.read_csv("dataset/HI-Small_Trans (1).csv")

# Set visualization style
sns.set_style("whitegrid")

# 1. Normal vs Laundering Transactions
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Is Laundering"
)

plt.title("Normal vs Laundering Transactions")
plt.xlabel("Transaction Type (0 = Normal, 1 = Laundering)")
plt.ylabel("Number of Transactions")

plt.xticks([0, 1], ["Normal", "Laundering"])

plt.tight_layout()
plt.savefig("transaction_distribution.png")
plt.show()

# 2. Payment Format Distribution
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    y="Payment Format",
    order=df["Payment Format"].value_counts().index
)

plt.title("Transaction Payment Format Distribution")
plt.xlabel("Number of Transactions")
plt.ylabel("Payment Format")

plt.tight_layout()
plt.savefig("payment_format.png")
plt.show()

# 3. Transaction Amount Distribution
plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="Amount Paid",
    bins=50
)

plt.title("Transaction Amount Distribution")
plt.xlabel("Amount Paid")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("amount_distribution.png")
plt.show()

print("All visualizations completed successfully!")
