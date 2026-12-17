
import pandas as pd
from pathlib import Path

print("=" * 65)
print(" AML PROJECT - INVESTIGATION AGENT")
print("=" * 65)

# Project paths
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "reports" / "transaction_monitoring_alerts.csv"

OUTPUT_FILE = BASE_DIR / "reports" / "aml_investigation_results.csv"

BANK_REPORT = BASE_DIR / "reports" / "aml_bank_activity_summary.csv"


# --------------------------------------------------
# STEP 1: LOAD MONITORING ALERTS
# --------------------------------------------------

print("\nLoading transaction monitoring alerts...")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Input file not found: {INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

print("Investigation Dataset Loaded Successfully!")
print("Total Flagged Transactions:", len(df))


# --------------------------------------------------
# STEP 2: VALIDATE REQUIRED COLUMNS
# --------------------------------------------------

required_columns = [
    "From Bank",
    "To Bank",
    "Risk Score",
    "Amount Received",
    "Receiving Currency"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )


# --------------------------------------------------
# STEP 3: ANALYZE BANK ACTIVITY
# --------------------------------------------------

print("\nAnalyzing Sender and Receiver Bank Activity...")

df["Risk Score"] = pd.to_numeric(
    df["Risk Score"], errors="coerce"
)

df["Amount Received"] = pd.to_numeric(
    df["Amount Received"], errors="coerce"
)

# Count appearances of each bank in flagged transactions
sender_counts = df["From Bank"].value_counts()
receiver_counts = df["To Bank"].value_counts()

df["Sender Alert Count"] = (
    df["From Bank"].map(sender_counts)
)

df["Receiver Alert Count"] = (
    df["To Bank"].map(receiver_counts)
)

# Identify repeated bank activity
df["Repeated Sender Activity"] = (
    df["Sender Alert Count"] > 1
)

df["Repeated Receiver Activity"] = (
    df["Receiver Alert Count"] > 1
)


# --------------------------------------------------
# STEP 4: ASSIGN INVESTIGATION PRIORITY
# --------------------------------------------------

print("\nAssigning Investigation Priorities...")

def assign_priority(score):

    if pd.isna(score):
        return "Needs Review"

    elif score >= 90:
        return "Critical"

    elif score >= 80:
        return "High"

    else:
        return "Standard"


df["Investigation Priority"] = (
    df["Risk Score"].apply(assign_priority)
)


# --------------------------------------------------
# STEP 5: GENERATE INVESTIGATION FINDINGS
# --------------------------------------------------

print("\nGenerating Investigation Findings...")

def generate_finding(row):

    findings = []

    if row["Risk Score"] >= 90:
        findings.append("Very High Risk Score")

    elif row["Risk Score"] >= 80:
        findings.append("Elevated Risk Score")

    if row["Repeated Sender Activity"]:
        findings.append("Repeated Sender Bank Activity")

    if row["Repeated Receiver Activity"]:
        findings.append("Repeated Receiver Bank Activity")

    if not findings:
        findings.append("Requires Standard Review")

    return "; ".join(findings)


df["Investigation Findings"] = df.apply(
    generate_finding,
    axis=1
)


# --------------------------------------------------
# STEP 6: SORT INVESTIGATION RESULTS
# --------------------------------------------------

df = df.sort_values(
    by="Risk Score",
    ascending=False
)


# --------------------------------------------------
# STEP 7: GENERATE BANK ACTIVITY REPORT
# --------------------------------------------------

print("\nGenerating Bank Activity Summary...")

sender_report = (
    df.groupby("From Bank")
    .agg(
        Flagged_Sent_Transactions=("From Bank", "size"),
        Maximum_Risk_Score=("Risk Score", "max")
    )
    .reset_index()
    .rename(columns={"From Bank": "Bank ID"})
)

sender_report["Bank Role"] = "Sender"

receiver_report = (
    df.groupby("To Bank")
    .agg(
        Flagged_Received_Transactions=("To Bank", "size"),
        Maximum_Risk_Score=("Risk Score", "max")
    )
    .reset_index()
    .rename(columns={"To Bank": "Bank ID"})
)

receiver_report["Bank Role"] = "Receiver"

bank_report = pd.concat(
    [sender_report, receiver_report],
    ignore_index=True,
    sort=False
)

bank_report.to_csv(BANK_REPORT, index=False)


# --------------------------------------------------
# STEP 8: SAVE INVESTIGATION RESULTS
# --------------------------------------------------

df.to_csv(OUTPUT_FILE, index=False)


# --------------------------------------------------
# STEP 9: DISPLAY INVESTIGATION SUMMARY
# --------------------------------------------------

print("\n" + "=" * 65)
print(" INVESTIGATION SUMMARY")
print("=" * 65)

print("\nTotal Transactions Investigated:", len(df))

print("\nInvestigation Priority Distribution:")

print(
    df["Investigation Priority"].value_counts()
)

print("\nRepeated Sender Activities:",
      df["Repeated Sender Activity"].sum())

print("Repeated Receiver Activities:",
      df["Repeated Receiver Activity"].sum())

print("\nAverage Risk Score:",
      round(df["Risk Score"].mean(), 2))

print("\nTop 10 Investigation Records:")

display_columns = [
    "From Bank",
    "To Bank",
    "Risk Score",
    "Investigation Priority",
    "Investigation Findings"
]

print(
    df[display_columns].head(10).to_string(index=False)
)


# --------------------------------------------------
# STEP 10: COMPLETION
# --------------------------------------------------

print("\nInvestigation Results Saved Successfully!")

print("Investigation Report:", OUTPUT_FILE)

print("Bank Activity Report:", BANK_REPORT)

print("\nAML INVESTIGATION AGENT COMPLETED SUCCESSFULLY!")
