"""
Experiment 4D: Perform ANOVA on Diabetes Datasets
"""
import pandas as pd
import numpy as np
from scipy.stats import f_oneway

# Load the Datasets
uci_diabetes = pd.read_csv("data/uci_diabetes.csv")
pima_diabetes = pd.read_csv("data/pima_diabetes.csv")

# Select Relevant Numerical Columns
numerical_columns = ["Glucose", "BloodPressure", "BMI"]

# Perform One-Way ANOVA
anova_results = {}
for col in numerical_columns:
    f_stat, p_value = f_oneway(uci_diabetes[col], pima_diabetes[col])
    anova_results[col] = {"F-statistic": f_stat, "P-value": p_value}

anova_df = pd.DataFrame(anova_results).T
print("\nANOVA Results:\n", anova_df)
