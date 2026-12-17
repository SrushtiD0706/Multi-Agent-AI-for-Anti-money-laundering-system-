
import pandas as pd
import joblib
import os

print("=" * 55)
print(" AML PROJECT - RISK SCORING SYSTEM")
print("=" * 55)

# 1. Load trained Random Forest model
model = joblib.load("models/random_forest_aml.pkl")

print("\nTrained Model Loaded Successfully!")

# 2. Load transaction dataset
df = pd.read_csv("dataset/aml_preprocessed.csv")
df = df.sample(n=100000, random_state=42)
print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# 3. Select transaction features
X = df.drop(columns=["Is Laundering"])

# 4. Process a sample of transactions
sample_size = min(100000, len(X))
X_sample = X.iloc[:sample_size].copy()

print("\nTransactions Selected:", sample_size)

# 5. Predict suspicious transaction probabilities
print("\nCalculating Transaction Risk Scores...")

probabilities = model.predict_proba(X_sample)[:, 1]

# 6. Calculate risk scores (0-100)
results = X_sample.copy()

results["Risk Score"] = probabilities * 100
# Display risk score statistics
print("\nRisk Score Statistics:")

print("Minimum:", results["Risk Score"].min())
print("Maximum:", results["Risk Score"].max())
print("Average:", results["Risk Score"].mean())

print("\nRisk Score Percentiles:")
print(results["Risk Score"].quantile(
    [0.50, 0.75, 0.90, 0.95, 0.99]
))

# 7. Assign risk categories
def assign_risk(score):
    if score >= 70:
        return "High Risk"
    elif score >= 30:
        return "Medium Risk"
    else:
        return "Low Risk"

results["Risk Category"] = results["Risk Score"].apply(
    assign_risk
)

# 8. Identify transactions requiring investigation
results["Investigation Required"] = (
    results["Risk Category"] == "High Risk"
)

# 9. Display risk distribution
print("\nRisk Category Distribution:")
print(results["Risk Category"].value_counts())

# 10. Display high-risk transactions
high_risk = results[
    results["Risk Category"] == "High Risk"
]

print("\nHigh Risk Transactions:", len(high_risk))

print("\nSample High Risk Transactions:")
print(high_risk.head(10))

# 11. Save risk scoring results
os.makedirs("reports", exist_ok=True)

results.to_csv(
    "reports/aml_risk_scoring_results.csv",
    index=False
)

print("\nRisk Scoring Results Saved Successfully!")
print("Location: reports/aml_risk_scoring_results.csv")

print("\nAML RISK SCORING COMPLETED SUCCESSFULLY!")
