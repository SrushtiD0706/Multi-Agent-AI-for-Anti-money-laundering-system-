
import pandas as pd
from pathlib import Path

print("=" * 65)
print(" AML PROJECT - RISK ASSESSMENT AGENT")
print("=" * 65)

# Project paths
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "reports" / "aml_investigation_results.csv"
OUTPUT_FILE = BASE_DIR / "reports" / "aml_risk_assessment_results.csv"

# STEP 1: Load investigation results

print("\nLoading Investigation Results...")

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"File not found: {INPUT_FILE}")

df = pd.read_csv(INPUT_FILE)

print("Dataset Loaded Successfully!")
print("Total Transactions:", len(df))

# STEP 2: Validate columns

required_columns = [
    "Risk Score",
    "Investigation Priority",
    "Amount Received",
    "Repeated Sender Activity",
    "Repeated Receiver Activity"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# STEP 3: Calculate assessment score

print("\nCalculating Final Assessment Scores...")

df["Risk Score"] = pd.to_numeric(
    df["Risk Score"], errors="coerce"
)

df["Amount Received"] = pd.to_numeric(
    df["Amount Received"], errors="coerce"
)

def calculate_assessment(row):

    score = row["Risk Score"]

    if pd.isna(score):
        return None

    assessment = score

    if row["Repeated Sender Activity"]:
        assessment += 5

    if row["Repeated Receiver Activity"]:
        assessment += 5

    if row["Investigation Priority"] == "Critical":
        assessment += 5

    elif row["Investigation Priority"] == "High":
        assessment += 3

    return min(assessment, 100)


df["Final Assessment Score"] = df.apply(
    calculate_assessment, axis=1
)

# STEP 4: Classify final risk

print("\nClassifying Final Risk Levels...")

def classify_risk(score):

    if pd.isna(score):
        return "Needs Review"

    elif score >= 90:
        return "Critical Risk"

    elif score >= 70:
        return "High Risk"

    elif score >= 40:
        return "Medium Risk"

    else:
        return "Low Risk"


df["Final Risk Category"] = (
    df["Final Assessment Score"].apply(classify_risk)
)

# STEP 5: Generate recommendations

print("\nGenerating Assessment Recommendations...")

def recommendation(category):

    if category == "Critical Risk":
        return "Urgent Human Investigation"

    elif category == "High Risk":
        return "Detailed Human Review"

    elif category == "Medium Risk":
        return "Enhanced Monitoring"

    elif category == "Low Risk":
        return "Routine Monitoring"

    return "Manual Data Review"


df["Recommended Action"] = (
    df["Final Risk Category"].apply(recommendation)
)

# STEP 6: Sort results

df = df.sort_values(
    by="Final Assessment Score",
    ascending=False
)

# STEP 7: Save assessment report

df.to_csv(OUTPUT_FILE, index=False)

# STEP 8: Display results

print("\n" + "=" * 65)
print(" RISK ASSESSMENT SUMMARY")
print("=" * 65)

print("\nTotal Assessed Transactions:", len(df))

print("\nFinal Risk Distribution:")

print(df["Final Risk Category"].value_counts())

print("\nAverage Assessment Score:",
      round(df["Final Assessment Score"].mean(), 2))

print("\nTop 10 Assessed Transactions:")

columns = [
    "From Bank",
    "To Bank",
    "Risk Score",
    "Final Assessment Score",
    "Final Risk Category",
    "Recommended Action"
]

print(df[columns].head(10).to_string(index=False))

# STEP 9: Completion

print("\nAssessment Results Saved Successfully!")
print("Location:", OUTPUT_FILE)

print("\nRISK ASSESSMENT AGENT COMPLETED SUCCESSFULLY!")
