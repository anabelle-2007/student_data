import pandas as pd
import sqlite3
data = pd.read_csv("clean_students.csv")
print("clean data collected:", data)
connection = sqlite3.connect("college.db")
data.to_sql("clean_students",connection,if_exists="replace",index=False)
count=pd.read_sql_query(
    "select count(*) as  total From clean_students",connection)
print("\n Total clean records:", count.iloc[0]['total'])


query1 = " select * from clean_students where marks>50"
data=pd.read_sql_query(query1,connection)
print("\n Data loaded successfully")
connection.close()
