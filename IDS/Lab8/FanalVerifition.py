import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 1000)

# 1. Load dataset and apply all cleaning and transformation steps
df = pd.read_csv('IDS/Lab8/waterQuality.csv')
df['ammonia'] = pd.to_numeric(df['ammonia'], errors='coerce')
df['is_safe'] = pd.to_numeric(df['is_safe'], errors='coerce')
df['ammonia_imputed'] = df['ammonia'].fillna(df['ammonia'].median())
df['nitrates_minmax'] = (df['nitrates'] - df['nitrates'].min()) / (df['nitrates'].max() - df['nitrates'].min())
df['nitrates_zscore'] = (df['nitrates'] - df['nitrates'].mean()) / df['nitrates'].std()
df['total_nitrogen'] = df['ammonia_imputed'] + df['nitrates'] + df['nitrites']

print("=========================================================================")
print("1. Final Dataset Shape & Column Verification")
print("=========================================================================")
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")

verify_table = pd.DataFrame({
    'Column Name': df.columns,
    'Data Type': df.dtypes.values,
    'Missing Count': df.isnull().sum().values
})
print("\nFinal Data Types and Missing Values Summary:")
print(verify_table.to_string(index=False))
