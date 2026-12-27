from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, MinMaxScaler

# អានឯកសារ CSV
csv_path = Path(__file__).parent / "waterQuality1 (2).csv"
df = pd.read_csv(csv_path)

# =========================================================
# 2.1 Activity A – Understand the Dataset
# =========================================================
print("=== 2.1 Activity A: Dataset Overview ===")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print("Column names & data types:\n", df.dtypes)

# =========================================================
# 2.2 Activity B – Data Inspection
# =========================================================
print("\n=== 2.2 Activity B: Data Inspection ===")
# 1. Missing values & special tokens (e.g., '#NUM!')
missing_count = df.isna().sum()
missing_pct = (missing_count / len(df)) * 100
print("Raw Missing Values:\n", pd.DataFrame({'Count': missing_count, 'Percent (%)': missing_pct}))

# ពិនិត្យមើលតម្លៃអក្សរពិសេសក្នុង Column ដែលមានប្រភេទជា object
for col in df.select_dtypes(include='object').columns:
    invalid_vals = df[pd.to_numeric(df[col], errors='coerce').isna()][col].unique()
    print(f"Special tokens in '{col}': {invalid_vals}")

# 2. Exact duplicates
print(f"\nExact duplicate rows: {df.duplicated().sum()}")

# 3. Numerical ranges (Min / Max) & Categorical values
df_num = df.apply(pd.to_numeric, errors='coerce')
print("\nNumerical Ranges (Min & Max):\n", df_num.describe().loc[['min', 'max']])
print("\nTarget variable 'is_safe' value counts:\n", df['is_safe'].value_counts(dropna=False))

# 4. Extreme observations (Boxplot for 'aluminium')
plt.figure(figsize=(6, 3))
plt.boxplot(df_num['aluminium'].dropna(), vert=False)
plt.title("Boxplot of Aluminium (Extreme Observations)")
plt.xlabel("Aluminium")
plt.tight_layout()
plt.show()

# =========================================================
# (សម្អាតទិន្នន័យពី Activity C មុននឹងចូល Activity D)
# =========================================================
df_clean = df_num.copy()
for col in df_clean.columns:
    if df_clean[col].isna().sum() > 0:
        df_clean[col] = df_clean[col].fillna(df_clean[col].median())
df_clean = df_clean.drop_duplicates()

# =========================================================
# 2.4 Activity D – Data Transformation
# =========================================================
print("\n=== 2.4 Activity D: Data Transformation ===")

# 1. Feature Scaling (ជ្រើសរើស 2 predictors: 'aluminium' និង 'arsenic')
cols_to_scale = ['aluminium', 'arsenic']
scaler = StandardScaler()  # ឬប្រើ MinMaxScaler()
scaled_values = scaler.fit_transform(df_clean[cols_to_scale])

df_clean['aluminium_zscore'] = scaled_values[:, 0]
df_clean['arsenic_zscore'] = scaled_values[:, 1]

print("Before vs After Scaling (Summary Statistics):")
print(df_clean[['aluminium', 'aluminium_zscore', 'arsenic', 'arsenic_zscore']].describe().loc[['min', 'mean', 'std', 'max']])
print("Skewness before vs after scaling:")
print(df_clean[['aluminium', 'aluminium_zscore']].skew())

# 2. Categorical encoding
# ពិនិត្យមើលថាតើមាន Categorical predictors ឬអត់ (ក្រៅពី target 'is_safe')
cat_cols = df_clean.drop(columns=['is_safe']).select_dtypes(include=['object', 'category']).columns.tolist()
print(f"\nCategorical predictors found: {cat_cols} (None, all predictors are numerical)")

# 3. Feature Engineering: បង្កើត Feature ថ្មីឈ្មោះ 'heavy_metals_total' (ផលបូកសារធាតុលោហៈធ្ងន់)
df_clean['heavy_metals_total'] = df_clean['arsenic'] + df_clean['cadmium'] + df_clean['lead'] + df_clean['mercury']
print("\nNew Feature 'heavy_metals_total' summary:")
print(df_clean['heavy_metals_total'].describe())

# =========================================================
# 2.5 Activity E – Verification
# =========================================================
print("\n=== 2.5 Activity E: Final Verification ===")
print(f"Final Row Count: {df_clean.shape[0]}, Final Column Count: {df_clean.shape[1]}")
print(f"Total Remaining Missing Values: {df_clean.isna().sum().sum()}")
print("Final Data Types:\n", df_clean.dtypes)
