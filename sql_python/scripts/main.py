# Extract the datas on sql and put it on csv

import pandas as pd
from sql_python.auth.conn import conn

df1 = pd.read_sql("SELECT * FROM sales_data;", conn)
path_file = r"E:\Git\my_repos\python_training\python_training\sql_python\assets\csv\output.csv"

df1.to_csv(path_file, index = False)
print(f"\n\nthe data has been saved to csv: {path_file}")