"""Predict the likely zone from four sensor readings using a saved model."""
import argparse
import joblib
import pandas as pd

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="gas_localization_model.joblib")
    parser.add_argument("--readings", required=True,
                        help="Four comma-separated values, e.g. 900,1600,700,500")
    args = parser.parse_args()
    values = [float(v.strip()) for v in args.readings.split(",")]
    if len(values) != 4:
        raise SystemExit("Please provide exactly four comma-separated readings.")
    model = joblib.load(args.model)
    frame = pd.DataFrame([values], columns=["zone_1", "zone_2", "zone_3", "zone_4"])
    print("Predicted class:", model.predict(frame)[0])
    if hasattr(model, "predict_proba"):
        print("Class probabilities:", dict(zip(model.classes_, model.predict_proba(frame)[0].round(3))))

if __name__ == "__main__":
    main()
