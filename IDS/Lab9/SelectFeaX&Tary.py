import pandas as pd
import numpy as np

# 1. Load the dataset and replace invalid '#NUM!' strings with NaN (found in Lab 08)
df = pd.read_csv("IDS/Lab8/waterQuality.csv", na_values=["#NUM!"])

# Drop rows with missing target values and cast target to integer
target = "is_safe"
df = df.dropna(subset=[target]).copy()
df[target] = df[target].astype(int)

# 2. Display dataset overview and inspect data issues
print("Dataset shape:", df.shape)
print("\nMissing values per column:\n", df.isnull().sum()[df.isnull().sum() > 0])
print("\nTarget class distribution:\n", df[target].value_counts(normalize=True))

# 3. Define X (Features) and y (Target)
# Exclude 'is_safe' and engineered columns from Lab 08 (if present) to prevent multicollinearity
cols_to_exclude = [target, "total_nitrogen", "ammonia_imputed"]
X = df.drop(columns=[c for c in cols_to_exclude if c in df.columns])
y = df[target]

print("\nSelected Features (20):", list(X.columns))
