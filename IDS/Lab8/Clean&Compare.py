import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Set display options to show full tables cleanly without truncation
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 1000)

# Load the raw dataset
df_raw = pd.read_csv('IDS/Lab8/waterQuality.csv')
df_clean = df_raw.copy()

print("1. Consistency & Missing Values Check and Repair")

# Convert '#NUM!' strings into true NaN (missing values)
df_clean['ammonia'] = pd.to_numeric(df_clean['ammonia'], errors='coerce')
df_clean['is_safe'] = pd.to_numeric(df_clean['is_safe'], errors='coerce')

print("Missing values count after converting '#NUM!' to NaN:")
print(df_clean[['ammonia', 'is_safe']].isnull().sum())

# Apply Median Imputation on 'ammonia' (create a new column)
median_ammonia = df_clean['ammonia'].median()
df_clean['ammonia_imputed'] = df_clean['ammonia'].fillna(median_ammonia)
print(f"\nMedian value of ammonia used for imputation: {median_ammonia}")

print("2. Before vs. After Imputation Statistical Comparison")
compare_stats = pd.DataFrame({
    'Metric': ['Count', 'Mean', 'Median (50%)', 'Std Dev', 'Min', 'Max'],
    'Before (Original ammonia)': [
        df_clean['ammonia'].count(),
        round(df_clean['ammonia'].mean(), 4),
        round(df_clean['ammonia'].median(), 4),
        round(df_clean['ammonia'].std(), 4),
        round(df_clean['ammonia'].min(), 4),
        round(df_clean['ammonia'].max(), 4)
    ],
    'After (Median Imputed)': [
        df_clean['ammonia_imputed'].count(),
        round(df_clean['ammonia_imputed'].mean(), 4),
        round(df_clean['ammonia_imputed'].median(), 4),
        round(df_clean['ammonia_imputed'].std(), 4),
        round(df_clean['ammonia_imputed'].min(), 4),
        round(df_clean['ammonia_imputed'].max(), 4)
    ]
})
print(compare_stats.to_string(index=False))

print("3. Exact Duplicates Check")
print("Row count before check:", len(df_clean))
print("Exact duplicate rows count:", df_clean.duplicated().sum())

print("4. Outliers Check using IQR on 'nitrates'")
Q1 = df_clean['nitrates'].quantile(0.25)
Q3 = df_clean['nitrates'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df_clean[(df_clean['nitrates'] < lower_bound) | (df_clean['nitrates'] > upper_bound)]
no_outliers = df_clean[(df_clean['nitrates'] >= lower_bound) & (df_clean['nitrates'] <= upper_bound)]

outlier_compare = pd.DataFrame({
    'Condition': ['With Outliers (All Data)', 'Without Outliers (IQR Filtered)'],
    'Count': [len(df_clean), len(no_outliers)],
    'Mean': [round(df_clean['nitrates'].mean(), 4), round(no_outliers['nitrates'].mean(), 4)],
    'Median': [round(df_clean['nitrates'].median(), 4), round(no_outliers['nitrates'].median(), 4)],
    'Std Dev': [round(df_clean['nitrates'].std(), 4), round(no_outliers['nitrates'].std(), 4)]
})
print(f"Outliers count in 'nitrates': {len(outliers)} rows (Upper Bound = {round(upper_bound, 2)})")
print(outlier_compare.to_string(index=False))

# Plot Before/After Histograms using comparable bin edges
bins = np.linspace(df_clean['ammonia'].min(), df_clean['ammonia'].max(), 25)
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.hist(df_clean['ammonia'].dropna(), bins=bins, color='skyblue', edgecolor='blue')
plt.title('Before Imputation (ammonia)')
plt.xlabel('Concentration')
plt.ylabel('Frequency')

plt.subplot(1, 2, 2)
plt.hist(df_clean['ammonia_imputed'], bins=bins, color='lightgreen', edgecolor='black')
plt.title('After Median Imputation (ammonia_imputed)')
plt.xlabel('Concentration')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()
