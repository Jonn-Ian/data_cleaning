import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


file = r"E:\Git\my_repos\python_training\python_training\sql_python\assets\csv\output.csv"

df = pd.read_csv(file, header = 0)

sns.boxplot(x = "year", y = "revenue", data = df)

plt.show()
