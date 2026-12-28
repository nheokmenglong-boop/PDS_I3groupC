import pandas as pd 

df = pd.read_csv('IDS/Lab8/waterQuality.csv')
print("========== Water Quality ==========")
print("count of Rows and Columns.", df.shape) #check count rows and columns

print("========== Type of Data ===========")
df.info() #check information our data

print("======= Date Water Quality ========")
print(df.head(10))

