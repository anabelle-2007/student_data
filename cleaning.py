import pandas as pd
data=pd.read_csv("raw_students.csv")
print("original students data:",data)
data=data.dropna()
print("cleaned students data:",data)
print("\n missing values:", data.isnull().sum())
data=data.drop_duplicates()
data=data.dropna()
data=data[
    (data["marks"]>=0)&
    (data["marks"]<=100)
]
data.to_csv("clean_students.csv",index=False)
print("\n Cleaned student data:",data)
print("\n Data cleaning completed successfully")