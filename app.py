
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import html

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AML Intelligence System",
    page_icon="🔍",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"


# =====================================================
# 2. CUSTOM DASHBOARD DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #f8fafc;
}

[data-testid="stSidebar"] {
    background-color: #172337;
}

[data-testid="stSidebar"] * {
    color: #f1f5f9 !important;
}

h1, h2, h3, h4 {
    color: #f8fafc !important;
}

p, label {
    color: #e2e8f0;
}

[data-testid="stMetric"] {
    background-color: #1e293b;
    border: 1px solid #475569;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #475569;
    border-radius: 10px;
}

.stButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: bold;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD DATASETS
# =====================================================

@st.cache_data
def load_data():

    risk = pd.read_csv(
        REPORT_DIR / "aml_risk_scoring_results.csv"
    )

    assessment = pd.read_csv(
        REPORT_DIR / "aml_risk_assessment_results.csv"
    )

    investigation = pd.read_csv(
        REPORT_DIR / "aml_investigation_results.csv"
    )

    return risk, assessment, investigation


# =====================================================
# 4. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🔍 AML SYSTEM")

st.sidebar.caption(
    "Multi-Agent Investigation Platform"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard Overview",
        "Risk Assessment",
        "Investigation Records",
        "Visualizations",
        "Final Reports"
    ]
)

st.sidebar.divider()

if st.sidebar.button("🔄 Refresh Data"):
    load_data.clear()
    st.rerun()

st.sidebar.divider()

st.sidebar.caption("AML Multi-Agent Framework")
st.sidebar.caption("Educational Project")


# =====================================================
# 5. MAIN APPLICATION
# =====================================================

try:

    risk_data, assessment_data, investigation_data = load_data()

    # Check required columns

    required_columns = [
        "Final Risk Category",
        "Risk Score"
    ]

    for column in required_columns:
        if column not in assessment_data.columns:
            if column == "Risk Score":
                continue

            st.error(
                f"Required column missing: {column}"
            )
            st.stop()

    # =================================================
    # 6. DASHBOARD HEADER
    # =================================================

    st.title("🔍 AML Intelligence Dashboard")

    st.caption(
        "Automated Anti-Money Laundering Transaction "
        "Investigation and Risk Scoring"
    )

    st.divider()

    # =================================================
    # 7. DASHBOARD OVERVIEW
    # =================================================

    if page == "Dashboard Overview":

        st.subheader("System Overview")

        total_transactions = len(risk_data)

        flagged_transactions = len(assessment_data)

        critical_risk = (
            assessment_data["Final Risk Category"]
            == "Critical Risk"
        ).sum()

        high_risk = (
            assessment_data["Final Risk Category"]
            == "High Risk"
        ).sum()

        # Metric cards

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Transactions",
            f"{total_transactions:,}"
        )

        col2.metric(
            "Flagged Transactions",
            f"{flagged_transactions:,}"
        )

        col3.metric(
            "Critical Risk",
            f"{critical_risk:,}"
        )

        col4.metric(
            "High Risk",
            f"{high_risk:,}"
        )

        st.divider()

        # Risk distribution chart

        left, right = st.columns(2)

        with left:

            st.subheader("Final Risk Distribution")

            risk_counts = (
                assessment_data["Final Risk Category"]
                .value_counts()
            )

            st.bar_chart(risk_counts)

        # Original risk score chart

        with right:

            st.subheader("Original Risk Score Distribution")

            if "Risk Score" in risk_data.columns:

                fig, ax = plt.subplots()

                fig.patch.set_facecolor("#1e293b")
                ax.set_facecolor("#1e293b")

                ax.hist(
                    risk_data["Risk Score"].dropna(),
                    bins=25,
                    edgecolor="white"
                )

                ax.set_xlabel(
                    "Risk Score",
                    color="white"
                )

                ax.set_ylabel(
                    "Number of Transactions",
                    color="white"
                )

                ax.set_title(
                    "Transaction Risk Scores",
                    color="white"
                )

                ax.tick_params(colors="white")

                st.pyplot(fig)
                plt.close(fig)

            else:

                st.info(
                    "Risk Score column not found in scoring data."
                )

        st.divider()

        # High-risk transaction records

        st.subheader("Recent High-Risk Transactions")

        high_records = assessment_data[
            assessment_data["Final Risk Category"].isin(
                ["Critical Risk", "High Risk"]
            )
        ]

        st.dataframe(
            high_records.head(10),
            width="stretch",
            hide_index=True
        )

    # =================================================
    # 8. RISK ASSESSMENT PAGE
    # =================================================

    elif page == "Risk Assessment":

        st.subheader("Transaction Risk Assessment")

        categories = (
            assessment_data["Final Risk Category"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_category = st.selectbox(
            "Filter by Risk Category",
            ["All"] + categories
        )

        filtered = assessment_data.copy()

        if selected_category != "All":

            filtered = filtered[
                filtered["Final Risk Category"]
                == selected_category
            ]

        st.write(
            "Matching transactions:",
            len(filtered)
        )

        st.dataframe(
            filtered,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            label="⬇️ Download Risk Assessment CSV",
            data=filtered.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="aml_risk_assessment.csv",
            mime="text/csv"
        )

    # =================================================
    # 9. INVESTIGATION RECORDS PAGE
    # =================================================

    elif page == "Investigation Records":

        st.subheader("Investigation Records")

        search = st.text_input(
            "Search investigation records"
        )

        filtered = investigation_data.copy()

        if search:

            text_columns = filtered.select_dtypes(
                include=["object", "string"]
            ).columns

            if len(text_columns) > 0:

                mask = filtered[text_columns].apply(
                    lambda column: column.str.contains(
                        search,
                        case=False,
                        na=False,
                        regex=False
                    )
                ).any(axis=1)

                filtered = filtered[mask]

        st.write(
            "Matching records:",
            len(filtered)
        )

        st.dataframe(
            filtered,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            label="⬇️ Download Investigation CSV",
            data=filtered.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="aml_investigation_records.csv",
            mime="text/csv"
        )

    # =================================================
    # 10. MODEL VISUALIZATIONS PAGE
    # =================================================

    elif page == "Visualizations":

        st.subheader("Random Forest Model Visualizations")

        st.write(
            "Visual analysis of the trained Random Forest AML model."
        )

        visualization_files = [
            ("Confusion Matrix", "aml_confusion_matrix.png"),
            ("ROC Curve", "aml_roc_curve.png"),
            ("Precision-Recall Curve", "aml_precision_recall_curve.png"),
            ("Feature Importance", "aml_feature_importance.png")
        ]

        col1, col2 = st.columns(2)

        for index, (caption, filename) in enumerate(visualization_files):

            file_path = REPORT_DIR / filename

            column = col1 if index % 2 == 0 else col2

            with column:

                st.markdown(f"**{caption}**")

                if file_path.exists():

                    st.image(
                        str(file_path),
                        caption=caption,
                        use_container_width=True
                    )

                else:

                    st.warning(
                        f"Visualization file not found: {filename}"
                    )

    # =================================================
    # 11. FINAL REPORTS PAGE
    # =================================================

    elif page == "Final Reports":

        st.subheader("Generated AML Reports")

        report_files = [
            "aml_final_investigation_report.txt",
            "aml_risk_summary.csv",
            "aml_risk_assessment_results.csv",
            "aml_investigation_results.csv",
            "aml_bank_activity_summary.csv",
            "transaction_monitoring_alerts.csv"
        ]

        for filename in report_files:

            file_path = REPORT_DIR / filename

            if file_path.exists():

                st.write(f"📄 {filename}")

                with open(file_path, "rb") as file:

                    st.download_button(
                        label=f"Download {filename}",
                        data=file.read(),
                        file_name=filename,
                        key=filename
                    )

        # Display final investigation report

        report_path = (
            REPORT_DIR /
            "aml_final_investigation_report.txt"
        )

        if report_path.exists():

            st.divider()

            st.subheader(
                "Final Investigation Report"
            )

            report_text = report_path.read_text(
                encoding="utf-8"
            )

            safe_report = html.escape(report_text)

            st.markdown(
                f"""
                <div style="
                    background-color: #1e293b;
                    color: #ffffff;
                    padding: 25px;
                    border-radius: 12px;
                    border: 1px solid #475569;
                    overflow-x: auto;
                ">
                    <pre style="
                        color: #ffffff;
                        white-space: pre-wrap;
                        font-size: 15px;
                        line-height: 1.8;
                        font-family: Consolas, monospace;
                    ">{safe_report}</pre>
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.warning(
                "Final investigation report not found."
            )


# =====================================================
# 12. ERROR HANDLING
# =====================================================

except FileNotFoundError as error:

    st.error(
        f"Required report file not found: {error}"
    )

    st.info(
        "Please run python main.py first "
        "to generate the reports."
    )

except Exception as error:

    st.error(
        f"Dashboard Error: {error}"
    )

