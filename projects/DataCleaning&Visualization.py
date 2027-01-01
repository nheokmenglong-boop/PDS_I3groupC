import matplotlib.pyplot as plt
import pandas as pd

# 1. Create sample messy data
data = {
    'Product': ['Rice', 'Coffee', 'Rice', 'Tea', 'Coffee', 'Sugar'],
    'Sales': [120.0, None, 120.0, 85.5, 200.0, -50.0],  # Contains None, duplicate, and invalid negative value
    'Region': ['Phnom Penh', 'Siem Reap', 'Phnom Penh', 'Battambang', 'Siem Reap', 'Phnom Penh'],
}
df = pd.DataFrame(data)

# 2. Clean the data
df = df.drop_duplicates()  # Remove duplicates
df = df[df['Sales'] >= 0]  # Remove invalid negative sales
df['Sales'] = df['Sales'].fillna(df['Sales'].median())  # Impute missing values

# 3. Summarize and Visualize
summary = df.groupby('Product')['Sales'].sum()
print('Cleaned Sales Summary:\n', summary)

summary.plot(kind='bar', color=['#2b5c8f', '#4a90e2', '#7fb3d5'], title='Total Sales by Product')
plt.ylabel('Sales ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('sales_report.png')
print("Saved chart to 'sales_report.png'")
