# Multi-Agent AI for Anti-Money Laundering Transaction Investigation and Risk Scoring

## Project Overview
This project presents a Multi-Agent AI-based Anti-Money Laundering (AML) system designed to analyze financial transactions, identify suspicious activities, assign risk scores, and support automated transaction investigation.

It uses a Machine Learning model and multiple intelligent agents to monitor transactions and generate investigation reports.

## Objectives
- Analyze financial transaction data.
- Detect potentially suspicious transactions.
- Predict laundering activities using Machine Learning.
- Assign risk scores to transactions.
- Investigate flagged transactions using multiple agents.
- Generate risk assessment and investigation reports.
- Display results through an interactive dashboard.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest Classifier
- Matplotlib and Seaborn
- Streamlit
- Joblib

## Dataset
The project uses the IBM/Kaggle HI-Small transaction dataset for training, testing, and analysis.

## System Workflow
1. Data Preprocessing
2. Exploratory Data Analysis
3. Random Forest Model Training
4. Transaction Monitoring Agent
5. Risk Scoring Agent
6. Investigation Agent
7. Risk Assessment Agent
8. Reporting Agent
9. Streamlit Dashboard

## Model Evaluation
The Random Forest model is evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Precision-Recall AUC
- Confusion Matrix

## Dashboard
The Streamlit dashboard provides:
- Dashboard Overview
- Risk Assessment
- Investigation Records
- Visualizations
- Final Reports

## Project Structure
```text
money transaction/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── dataset/
│
├── models/
│
├── agents/
│
└── reports/
```

## How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit dashboard
```bash
streamlit run app.py
```

### 3. Run the complete agent workflow
```bash
python main.py
```

## Project Purpose
This project is developed as an academic mini-project to demonstrate how Machine Learning and multi-agent workflows can support suspicious transaction detection and risk-based investigation.

**Note:** This system is an academic prototype. Its predictions and risk scores require human review and should not be treated as confirmed financial crime findings.