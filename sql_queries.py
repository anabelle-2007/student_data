import pandas as pd
import sqlite3
connection=sqlite3.connect("college.db")
query1="select * from clean_students order by marks asc"
query2="select * from clean_students limit 2"
data1=pd.read_sql_query(query1,connection)
data2=pd.read_sql_query(query2,connection)
print(data1,data2)