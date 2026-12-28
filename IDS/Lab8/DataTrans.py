import pandas as pd
import numpy as np

# Configure terminal display options to show full tables cleanly
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 1000)

# Load and prepare the cleaned dataset from Activity C
df = pd.read_csv('IDS/Lab8/waterQuality.csv')
df['ammonia'] = pd.to_numeric(df['ammonia'], errors='coerce')
df['is_safe'] = pd.to_numeric(df['is_safe'], errors='coerce')
df['ammonia_imputed'] = df['ammonia'].fillna(df['ammonia'].median())

print("=========================================================================")
print("1. Feature Scaling (Min-Max Scaling & Z-Score Standardization)")
print("=========================================================================")

# Select two numerical predictors: 'ammonia_imputed' and 'nitrates'
cols_to_scale = ['ammonia_imputed', 'nitrates']

for col in cols_to_scale:
    # Compute Min-Max Scaling [0, 1]
    df[col + '_minmax'] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
    # Compute Z-Score Standardization (Mean = 0, Std = 1)
    df[col + '_zscore'] = (df[col] - df[col].mean()) / df[col].std()

# Create a Before vs. After Scaling comparison table
scaling_summary = pd.DataFrame({
    'Feature': [
        'ammonia_imputed (Original)', 'ammonia_minmax', 'ammonia_zscore',
        'nitrates (Original)', 'nitrates_minmax', 'nitrates_zscore'
    ],
    'Min': [
        df['ammonia_imputed'].min(), df['ammonia_imputed_minmax'].min(), df['ammonia_imputed_zscore'].min(),
        df['nitrates'].min(), df['nitrates_minmax'].min(), df['nitrates_zscore'].min()
    ],
    'Max': [
        df['ammonia_imputed'].max(), df['ammonia_imputed_minmax'].max(), df['ammonia_imputed_zscore'].max(),
        df['nitrates'].max(), df['nitrates_minmax'].max(), df['nitrates_zscore'].max()
    ],
    'Mean': [
        df['ammonia_imputed'].mean(), df['ammonia_imputed_minmax'].mean(), df['ammonia_imputed_zscore'].mean(),
        df['nitrates'].mean(), df['nitrates_minmax'].mean(), df['nitrates_zscore'].mean()
    ],
    'Std Dev': [
        df['ammonia_imputed'].std(), df['ammonia_imputed_minmax'].std(), df['ammonia_imputed_zscore'].std(),
        df['nitrates'].std(), df['nitrates_minmax'].std(), df['nitrates_zscore'].std()
    ],
    'Skewness': [
        df['ammonia_imputed'].skew(), df['ammonia_imputed_minmax'].skew(), df['ammonia_imputed_zscore'].skew(),
        df['nitrates'].skew(), df['nitrates_minmax'].skew(), df['nitrates_zscore'].skew()
    ]
}).round(4)

print(scaling_summary.to_string(index=False))

print("\n=========================================================================")
print("2. Feature Engineering: New Feature 'total_nitrogen' (ammonia + nitrates + nitrites)")
print("=========================================================================")

# Create a new feature representing total nitrogen compound concentration
df['total_nitrogen'] = df['ammonia_imputed'] + df['nitrates'] + df['nitrites']

# Display a Before vs. After preview table (first 5 rows)
preview_cols = ['ammonia_imputed', 'nitrates', 'nitrites', 'total_nitrogen', 'nitrates_minmax', 'nitrates_zscore' , 'ammonia_imputed_zscore']
print(df[preview_cols].head().round(4).to_string(index=False))
