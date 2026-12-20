import pandas as pd
import sqlite3
data=pd.read_csv(r"C:\Users\anith\OneDrive\Desktop\anabelle\project1\student.csv")
print(data)
connection=sqlite3.connect("college.db")
data.to_sql("student",connection,if_exists="replace",index=False)
connection.close()
print("data ingestion completed successfully")
