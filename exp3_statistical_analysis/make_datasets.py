"""
Generates the small sample datasets used by exp3 and exp4:
  - uci_diabetes.csv   (100 rows, sampled from the real Pima dataset)
  - pima_diabetes.csv  (100 rows, sampled from the real Pima dataset, different seed)
These act as two independent samples, exactly as the lab manual treats
"UCI Diabetes" and "Pima Indians Diabetes" as two separate datasets to compare.
"""
import pandas as pd

full = pd.read_csv("/home/claude/dav-lab/exp5_model_building/data/diabetes9.csv")
cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI",
        "DiabetesPedigreeFunction", "Age", "Outcome"]

uci_sample = full[cols].sample(n=100, random_state=1).reset_index(drop=True)
pima_sample = full[cols].sample(n=100, random_state=7).reset_index(drop=True)

uci_sample.to_csv("/home/claude/dav-lab/exp3_statistical_analysis/data/uci_diabetes.csv", index=False)
pima_sample.to_csv("/home/claude/dav-lab/exp3_statistical_analysis/data/pima_diabetes.csv", index=False)

print("uci_diabetes.csv and pima_diabetes.csv created:")
print(uci_sample.head())
print(pima_sample.head())
