#!/bin/bash
# Builds datasets and runs all Data Analytics & Visualization (CS4503) lab experiments.
# Requires: Python 3 + packages in requirements.txt
#   pip install -r requirements.txt --break-system-packages   (Linux, externally-managed envs)
set -e

echo "=== Exp1: Installation and exploration ==="
cd exp1_installation && python3 check_libraries.py && cd ..

echo -e "\n=== Exp2: Data handling and analysis ==="
cd exp2_data_handling
python3 make_datasets.py
echo "--- 2A NumPy arrays ---"; python3 A_numpy_arrays.py
echo "--- 2B Pandas DataFrames ---"; python3 B_pandas_dataframe.py
echo "--- 2C Reading data (csv/xlsx/web) ---"; python3 C_reading_data.py
echo "--- 2D Iris descriptive analytics ---"; python3 D_iris_descriptive.py
cd ..

echo -e "\n=== Exp3: Statistical analysis using diabetes datasets ==="
cd exp3_statistical_analysis
python3 make_datasets.py
echo "--- 3A Univariate ---"; python3 A_univariate.py
echo "--- 3B Bivariate (linear + logistic) ---"; python3 B_bivariate.py
echo "--- 3C Multiple regression ---"; python3 C_multiple_regression.py
echo "--- 3D Comparison ---"; python3 D_comparison.py
cd ..

# exp4 and exp5 reuse the diabetes datasets generated above
mkdir -p exp4_visualization_hypothesis/data exp5_model_building/data
cp exp3_statistical_analysis/data/uci_diabetes.csv exp3_statistical_analysis/data/pima_diabetes.csv exp4_visualization_hypothesis/data/
cp exp3_statistical_analysis/data/uci_diabetes.csv exp3_statistical_analysis/data/pima_diabetes.csv exp5_model_building/data/

echo -e "\n=== Exp4: Data visualization and hypothesis testing ==="
cd exp4_visualization_hypothesis
echo "--- 4A Normal curves ---"; python3 A_normal_curves.py
echo "--- 4B Z-test ---"; python3 B_ztest.py
echo "--- 4C T-test ---"; python3 C_ttest.py
echo "--- 4D ANOVA ---"; python3 D_anova.py
cd ..

echo -e "\n=== Exp5: Model building and validation ==="
cd exp5_model_building
echo "--- 5A Linear models ---"; python3 A_linear_model.py
echo "--- 5B Logistic models ---"; python3 B_logistic_model.py
echo "--- 5C Time series (ARIMA) ---"; python3 C_time_series.py
cd ..

echo -e "\nAll DAV lab experiments completed successfully."
