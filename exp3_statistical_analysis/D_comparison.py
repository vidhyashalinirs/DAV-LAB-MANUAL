"""
Experiment 3D: Comparison of Analysis Results Between UCI and Pima Diabetes Datasets

Note: the manual's own version of this script re-reads the raw CSVs and prints
two hardcoded example R2/accuracy numbers rather than computing anything. Here
we instead compute the real comparison from the datasets and from the actual
models fit in 3B/3C, so the numbers reported are genuine, not placeholders.
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import r2_score, accuracy_score

uci_diabetes = pd.read_csv("data/uci_diabetes.csv")
pima_diabetes = pd.read_csv("data/pima_diabetes.csv")

numerical_columns = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI",
                      "DiabetesPedigreeFunction", "Age"]

print("Comparison of Univariate Analysis Results (Mean values):")
comparison = pd.DataFrame({
    "UCI Mean": uci_diabetes[numerical_columns].mean(),
    "Pima Mean": pima_diabetes[numerical_columns].mean(),
    "UCI Std": uci_diabetes[numerical_columns].std(),
    "Pima Std": pima_diabetes[numerical_columns].std(),
})
print(comparison)

# Recompute the same bivariate/multiple regression models as 3B/3C for a fair comparison
def linreg_r2(df):
    X = df[["Glucose"]]
    y = df["BMI"]
    model = LinearRegression().fit(X, y)
    return r2_score(y, model.predict(X))

def logreg_accuracy(df):
    X = df[["Glucose", "BloodPressure", "BMI", "Age"]]
    y = df["Outcome"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
    return accuracy_score(y_test, model.predict(X_test))

uci_r2 = linreg_r2(uci_diabetes)
pima_r2 = linreg_r2(pima_diabetes)
uci_accuracy = logreg_accuracy(uci_diabetes) * 100
pima_accuracy = logreg_accuracy(pima_diabetes) * 100

print(f"\nLinear Regression R\u00b2 Scores: UCI - {uci_r2:.4f}, Pima - {pima_r2:.4f}")
print(f"Logistic Regression Accuracy: UCI - {uci_accuracy:.2f}%, Pima - {pima_accuracy:.2f}%")
