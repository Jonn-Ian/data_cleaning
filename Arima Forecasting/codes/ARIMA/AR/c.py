import pandas as pd

path_file = r"E:\Git\my_repos\python_training\python_training\Arima Forecasting\codes\assets\output\cleansed.csv"
df = pd.read_csv(path_file, header=0)

# Create a proper datetime column from year and month
df['date'] = pd.to_datetime(df[['year','month']].assign(day=1))

# Extract month name
df['month_name'] = df['date'].dt.month_name()

# Sort by year and month
df = df.sort_values(by=["year", "month"], inplace=False)

# Group by year and month_name, then calculate average revenue
avg_by_year_month = df.groupby(["year", "month_name"])["revenue"].mean().reset_index()


for _, row in avg_by_year_month.iterrows():
    print(f"{row['year']}: {row['month_name']}: {row['revenue']:.2f}")