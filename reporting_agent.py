
import pandas as pd
from pathlib import Path
from datetime import datetime

print("=" * 65)
print(" AML PROJECT - REPORTING AGENT")
print("=" * 65)

# Project paths
BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"

INPUT_FILE = REPORT_DIR / "aml_risk_assessment_results.csv"

OUTPUT_FILE = REPORT_DIR / "aml_final_investigation_report.txt"

SUMMARY_FILE = REPORT_DIR / "aml_risk_summary.csv"

# STEP 1: Load assessment results

print("\nLoading Risk Assessment Results...")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Assessment file not found: {INPUT_FILE}"
    )

df = pd.read_csv(INPUT_FILE)

print("Dataset Loaded Successfully!")
print("Total Records:", len(df))

# STEP 2: Validate columns

required_columns = [
    "Risk Score",
    "Final Assessment Score",
    "Final Risk Category",
    "Investigation Priority",
    "Recommended Action"
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# STEP 3: Calculate statistics

print("\nGenerating Risk Statistics...")

total = len(df)

average_risk = df["Risk Score"].mean()

average_assessment = df[
    "Final Assessment Score"
].mean()

risk_distribution = (
    df["Final Risk Category"].value_counts()
)

priority_distribution = (
    df["Investigation Priority"].value_counts()
)

# STEP 4: Generate summary CSV

summary = risk_distribution.rename_axis(
    "Risk Category"
).reset_index(name="Transaction Count")

summary["Percentage"] = (
    summary["Transaction Count"] / total * 100
).round(2)

summary.to_csv(SUMMARY_FILE, index=False)

# STEP 5: Identify top priority records

print("\nIdentifying Top Priority Transactions...")

top_records = df.sort_values(
    by="Final Assessment Score",
    ascending=False
).head(10)

# STEP 6: Generate final report

print("\nGenerating Final AML Report...")

report_lines = []

report_lines.append("=" * 65)
report_lines.append(" FINAL AML INVESTIGATION REPORT")
report_lines.append("=" * 65)

report_lines.append(
    f"\nReport Generated: {datetime.now()}"
)

report_lines.append("\n1. OVERALL SUMMARY")
report_lines.append("-" * 45)

report_lines.append(
    f"Total Transactions Assessed: {total}"
)

report_lines.append(
    f"Average Original Risk Score: {average_risk:.2f}"
)

report_lines.append(
    f"Average Final Assessment Score: {average_assessment:.2f}"
)

report_lines.append("\n2. FINAL RISK DISTRIBUTION")
report_lines.append("-" * 45)

for category, count in risk_distribution.items():
    percentage = count / total * 100

    report_lines.append(
        f"{category}: {count} ({percentage:.2f}%)"
    )

report_lines.append("\n3. INVESTIGATION PRIORITY")
report_lines.append("-" * 45)

for priority, count in priority_distribution.items():
    report_lines.append(
        f"{priority}: {count}"
    )

report_lines.append("\n4. TOP 10 TRANSACTIONS")
report_lines.append("-" * 45)

for index, (_, row) in enumerate(
    top_records.iterrows(), start=1
):

    report_lines.append(
        f"{index}. From Bank: {row.get('From Bank', 'N/A')}"
    )

    report_lines.append(
        f"   To Bank: {row.get('To Bank', 'N/A')}"
    )

    report_lines.append(
        f"   Assessment Score: "
        f"{row['Final Assessment Score']:.2f}"
    )

    report_lines.append(
        f"   Risk Category: {row['Final Risk Category']}"
    )

    report_lines.append(
        f"   Action: {row['Recommended Action']}"
    )

report_lines.append("\n5. RECOMMENDATION")
report_lines.append("-" * 45)

report_lines.append(
    "Transactions with high assessment scores should "
    "receive appropriate human review."
)

report_lines.append(
    "Review transaction patterns, supporting records "
    "and relevant context before making conclusions."
)

report_lines.append(
    "\nAutomated risk scores are screening indicators, "
    "not proof of money laundering."
)

report_lines.append("\n" + "=" * 65)
report_lines.append(" END OF AML INVESTIGATION REPORT")
report_lines.append("=" * 65)

# Save report
with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write("\n".join(report_lines))

# STEP 7: Display report summary

print("\n" + "=" * 65)
print(" REPORTING SUMMARY")
print("=" * 65)

print("\nTotal Transactions:", total)

print("\nRisk Distribution:")
print(risk_distribution)

print("\nAverage Risk Score:", round(average_risk, 2))

print(
    "Average Assessment Score:",
    round(average_assessment, 2)
)

print("\nFinal Reports Generated Successfully!")

print("Text Report:", OUTPUT_FILE)
print("Risk Summary:", SUMMARY_FILE)

print("\nAML REPORTING AGENT COMPLETED SUCCESSFULLY!")
