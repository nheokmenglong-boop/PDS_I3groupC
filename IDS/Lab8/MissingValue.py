import pandas as pd 

df = pd.read_csv("IDS/Lab8/waterQuality1 (2).csv")

print("___missing value on column___")
print(df.isna().sum())

print("___missing value on row___")
print(df[df.isna().any(axis=1)])

df = pd.read_csv("IDS/Lab8/waterQuality1 (2).csv", na_values=['?','-', 'N/A','missing'])