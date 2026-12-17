
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score
)

print("=" * 50)
print(" AML PROJECT - RANDOM FOREST MODEL TRAINING")
print("=" * 50)

# 1. Load preprocessed dataset
df = pd.read_csv("dataset/aml_preprocessed.csv")

print("\nDataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# 2. Separate features and target
X = df.drop(columns=["Is Laundering"])
y = df["Is Laundering"]

# 3. Identify categorical and numerical columns
categorical_cols = X.select_dtypes(
    include=["object", "category", "string"]
).columns.tolist()

numerical_cols = X.select_dtypes(
    include=["number"]
).columns.tolist()

print("\nCategorical Columns:", categorical_cols)
print("Numerical Columns:", numerical_cols)

# 4. Train-test splitting
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

# 5. Encode categorical columns
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_cols
        ),
        (
            "numerical",
            "passthrough",
            numerical_cols
        )
    ]
)

# 6. Initialize Random Forest Classifier
rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=20,
    min_samples_leaf=2,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)

# 7. Create machine learning pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", rf_model)
    ]
)

# 8. Train the model
print("\nStarting Random Forest Model Training...")

model.fit(X_train, y_train)

print("\nModel Training Completed Successfully!")

# 9. Make predictions
print("\nGenerating Predictions...")

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# 10. Evaluate model
print("\n" + "=" * 50)
print(" MODEL EVALUATION RESULTS")
print("=" * 50)

print("\nAccuracy:", accuracy_score(y_test, y_pred))

print("Precision:", precision_score(
    y_test, y_pred, zero_division=0
))

print("Recall:", recall_score(
    y_test, y_pred, zero_division=0
))

print("F1 Score:", f1_score(
    y_test, y_pred, zero_division=0
))

print("PR-AUC:", average_precision_score(y_test, y_prob))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# 11. Save trained model
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/random_forest_aml.pkl")

print("\nTrained Model Saved Successfully!")
print("Location: models/random_forest_aml.pkl")

print("\nAML RANDOM FOREST TRAINING COMPLETED!")

