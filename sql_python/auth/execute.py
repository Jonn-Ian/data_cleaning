import pandas as pd
from conn import conn

cursor = conn.cursor()

path_file = r"E:\Git\my_repos\python_training\python_training\sql_python\assets\sql\db.sql"

with open(path_file, "r") as f:
    sql_script = f.read()


for statement in sql_script.split(";"):
    if statement.strip():
        cursor.execute(statement)

# saving the changes
conn.commit()
print("✅ SQL file executed successfully")

cursor.close()
conn.close()
