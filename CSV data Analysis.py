import pandas as pd
data=pd.read_csv("student.csv")
print("First 5 rows:")
print(data.head())
print("\n Info:")
print(data.info())
print("\n Summary:")
print(data.describe())
if 'Marks' in data.columns:
    print("\n Average marks:",data['Marks'].mean())