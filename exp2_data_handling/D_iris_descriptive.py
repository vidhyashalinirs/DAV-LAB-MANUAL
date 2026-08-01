"""
Experiment 2D: Exploring Descriptive Analytics Using the Iris Dataset
"""
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('data/iris_dataset.csv')

# Display basic information and summary statistics
print("Basic Information:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())

# Perform univariate analysis - species count
print("\nSpecies Count:")
print(df['species'].value_counts())

# Visualize data distributions using histograms
df.hist(figsize=(8, 6), edgecolor='black')
plt.suptitle('Feature Distributions')
plt.savefig('iris_histograms.png', dpi=110, bbox_inches='tight')
plt.close()

# Boxplot for Sepal Length
plt.figure()
sns.boxplot(data=df, x='species', y='sepal length (cm)')
plt.title('Sepal Length Comparison')
plt.savefig('iris_boxplot.png', dpi=110, bbox_inches='tight')
plt.close()

# Pairplot to analyze feature relationships
sns.pairplot(df, hue='species')
plt.savefig('iris_pairplot.png', dpi=110, bbox_inches='tight')
plt.close()

print("\nSaved iris_histograms.png, iris_boxplot.png, iris_pairplot.png")
