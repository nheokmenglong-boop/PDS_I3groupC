## DataFrame is a 2-dimensional labeled data structure with columns of potentially different types. You can think of it like a spreadsheet or SQL table, or a dict of Series objects. It is generally the most commonly used pandas object.
# import pandas as pd

# data = {
#     "name": ["Sokha", "Dara", "Lina"],
#     "age":  [21, 22, 20],
#     "gpa":  [3.8, 3.5, 3.9],
# }
# df = pd.DataFrame(data)
# print(df)

## Cleaning data in a DataFrame
# drop_duplicates() - remove duplicate rows
# import pandas as pd 
# data = {
#     'ID':[1230, 1231, 1231, 1230, 1232, 1234],
#     'Name': ['Alice', 'Bob', 'Charlie', 'Alice', 'David', 'Eve'],
    
# }
# df = pd.DataFrame(data)
# print("Original DataFrame:")
# print(df)

# df_cleaned = df.drop_duplicates()
# print("\nDataFrame after removing duplicates:")
# print(df_cleaned)

#fillna() - fill missing values
# import pandas as pd 
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
#     'Age': [25, 30, None, 35, None],
# }
# df = pd.DataFrame(data)
# print("Original DataFrame:")
# print(df)
# df['Age'] = df['Age'].fillna(0)
# print("\nDataFrame after filling missing values:")
# print(df)

#dropna() - remove rows with missing values

# import pandas as pd 
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
#     'Age': [25, 30, None, 35, None],
#     'City': ['New York', 'Los Angeles', 'Chicago', None, 'Houston'],
# }
# df = pd.DataFrame(data)
# print("Original DataFrame:")
# print(df)
# df_cleaned = df.dropna()
# print("\nDataFrame after removing rows with missing values:") 
# print(df_cleaned)

# astype() - convert data types of columns
# import pandas as pd
# data = {
#     'Product': ['A', 'B', 'C', 'D'],
#     'Price': ['10.5', '20.0', '15.75', '25.25']
# }
# df = pd.DataFrame(data)
# print("Original DataFrame:")
# print(df)
# df['Price'] = df['Price'].astype(float)
# print("\nDataFrame after converting 'Price' column to float:")
# print(df.dtypes)