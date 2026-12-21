# Student Data Engineering Project

## Project Overview
This project demonstrates a basic Data Engineering pipeline using Python, Pandas, and SQLite.

It extracts student information from CSV files, cleans the data, stores it in an SQLite database, and retrieves records using SQL queries.

## Technologies Used
- Python
- Pandas
- SQLite
- SQL
- Git and GitHub
- VS Code

## Project Workflow

1. **Data Extraction:** Read student data from CSV files.
2. **Data Cleaning:** Remove duplicate records, missing values, and invalid marks.
3. **Data Loading:** Store cleaned records in the `college.db` SQLite database.
4. **Data Retrieval:** Retrieve student records from the database.
5. **SQL Operations:** Perform filtering, sorting, grouping, and aggregate operations.

## Project Files

| File | Description |
|---|---|
| `student.csv` | Original student data |
| `raw_students.csv` | Student data containing errors |
| `cleaning.py` | Cleans the raw data |
| `clean_students.csv` | Cleaned student data |
| `load_clean_data.py` | Loads cleaned data into SQLite |
| `college.db` | SQLite database |
| `retrieve_data.py` | Retrieves student records |
| `sql_queries.py` | Executes SQL queries |
| `verify_data.py` | Verifies stored records |

## How to Run

1. Install Pandas:

   `pip install pandas`

2. Run the cleaning program:

   `python cleaning.py`

3. Load cleaned data:

   `python load_clean_data.py`

4. Retrieve records:

   `python retrieve_data.py`

5. Execute SQL queries:

   `python sql_queries.py`

## Learning Outcomes

- Understanding ETL pipelines.
- Working with CSV files using Pandas.
- Cleaning and validating data.
- Storing data in SQLite.
- Performing SQL queries.
- Using Git and GitHub for version control.