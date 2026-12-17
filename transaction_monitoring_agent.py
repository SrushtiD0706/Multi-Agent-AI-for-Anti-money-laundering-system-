import pandas as pd
from pathlib import Path

print("=" * 60)
print(" AML PROJECT - TRANSACTION MONITORING AGENT")
print("=" * 60)

# Project paths
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "reports" / "aml_risk_scoring_results.csv"
OUTPUT_FILE = BASE_DIR / "reports" / "transaction_monitoring_alerts.csv"

# Load risk scoring results
print("\nLoading risk scoring results...")

df = pd.read_csv(INPUT_FILE)

print("Dataset Loaded Successfully!")
print("Total Transactions:", len(df))

# Identify suspicious transactions
print("\nIdentifying High Risk Transactions...")

if "Investigation Required" in df.columns:
    alerts = df[
        df["Investigation Required"]
        .astype(str).str.lower().isin(["true", "1", "yes"])
    ].copy()

elif "Risk Category" in df.columns:
    alerts = df[
        df["Risk Category"] == "High Risk"
    ].copy()

else:
    raise ValueError("Risk Category or Investigation Required column missing!")

# Sort alerts by risk score
if "Risk Score" in alerts.columns:
    alerts = alerts.sort_values(
        by="Risk Score",
        ascending=False
    )

# Save monitoring alerts
alerts.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\nMONITORING RESULTS")
print("-" * 40)

print("Total Transactions:", len(df))
print("Transactions Flagged:", len(alerts))

if "Risk Category" in df.columns:
    print("\nRisk Category Distribution:")
    print(df["Risk Category"].value_counts())

print("\nTop 10 High Risk Transactions:")

if not alerts.empty:
    print(alerts.head(10).to_string(index=False))
else:
    print("No transactions flagged.")
print("\nMonitoring Alerts Saved Successfully!")
print("Location:", OUTPUT_FILE)

print("\nTRANSACTION MONITORING COMPLETED!")
