"""
Experiment 3C: Statistical Analysis Using Diabetes Datasets - Multiple Regression Analysis
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load the Datasets
uci_diabetes = pd.read_csv("data/uci_diabetes.csv")
pima_diabetes = pd.read_csv("data/pima_diabetes.csv")

# Select Relevant Features and Target Variable
features = ["Glucose", "BloodPressure", "Age"]
target = "BMI"

def multiple_regression_analysis(df, dataset_name):
    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)

    print(f"\n{dataset_name} - Multiple Regression R\u00b2 Score: {r2:.4f}")

multiple_regression_analysis(uci_diabetes, "UCI Diabetes Dataset")
multiple_regression_analysis(pima_diabetes, "Pima Indians Diabetes Dataset")
