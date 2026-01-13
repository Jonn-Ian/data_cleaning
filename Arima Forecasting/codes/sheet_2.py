import pandas as pd

path_file = r"E:\Git\my_repos\python_training\python_training\Arima Forecasting\codes\assets\output\cleansed.csv"

df_1 = pd.read_csv("cleansed", sheet_name = 0, header = 0)
df_2 = pd.read_csv("ARIMA", sheet_name = 1, header = 0)