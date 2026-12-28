import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("IDS/Lab8/waterQuality.csv")

# 1. Check Missing Value and Report
missing_count = df.isnull().sum()
missing_percent = (df.isnull().sum()/len(df)) * 100
missing_report = pd.DataFrame({
    "Missing Count": missing_count,
    "Percentage (%)": missing_percent.round(2)
})
print("\n========== Report Missing Value =========")
print(missing_report)
print("\n========== Data Type ==========")
print(df.dtypes)


# 2. Check Duplicate Rows 
duplicates = df.duplicated().sum()
print("\n============= Duplicated Row =============")
print("Count of duplicates row :", duplicates)

# 3. Check range & Inconsistencies
print("\n============== Range & Inconsistencies =============")
print(df.describe().T[['min','25%','50%','75%','max','mean','std']].round(4))

num_cols = df.select_dtypes(include=['number']).columns
print("\n========Count negetive on rows & columns========")
print((df[num_cols] < 0).sum())

print("\n========== show water that safe ==========")
print("our data:", df["is_safe"].value_counts(dropna= False))

# 4. Extreme Observation 
plt.figure(figsize=(8, 4))
df.boxplot(column=['nitrates'])
plt.title('Boxplot of Nitrates (Extreme Observations Check)')
plt.ylabel('Concentration')
plt.show()
