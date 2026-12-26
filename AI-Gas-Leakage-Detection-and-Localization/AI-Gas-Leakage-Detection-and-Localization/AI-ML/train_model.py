"""Train a baseline Random Forest model from labelled four-zone readings."""
import argparse
from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer

FEATURES = ["zone_1", "zone_2", "zone_3", "zone_4"]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="../Dataset/synthetic_demo_dataset.csv")
    parser.add_argument("--model-out", default="gas_localization_model.joblib")
    args = parser.parse_args()

    data = pd.read_csv(args.data)
    required = FEATURES + ["label"]
    missing = [c for c in required if c not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if data["label"].nunique() < 2:
        raise ValueError("At least two label classes are required.")

    X, y = data[FEATURES], data["label"]
    stratify = y if y.value_counts().min() >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=stratify
    )
    model = make_pipeline(
        SimpleImputer(strategy="median"),
        RandomForestClassifier(n_estimators=250, random_state=42,
                               class_weight="balanced")
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    print("Evaluation on held-out rows (demo data is synthetic):")
    print(classification_report(y_test, pred, zero_division=0))
    print("Confusion matrix:\n", confusion_matrix(y_test, pred, labels=sorted(y.unique())))
    output = Path(args.model_out)
    joblib.dump(model, output)
    print(f"Saved model to: {output.resolve()}")

if __name__ == "__main__":
    main()
