import sqlite3
import pandas as pd
connection=sqlite3.connect("college.db")
data=pd.read_sql_query(
    "select *from student",connection)
print("data stored in database :")
print(data)
print("total students:",len(data))
connection.close()
