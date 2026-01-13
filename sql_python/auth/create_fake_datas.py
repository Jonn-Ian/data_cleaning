from conn import conn
import random
from faker import Faker
import calendar

cursor = conn.cursor()
fake = Faker()

# create 1000 fake training data rows
for _ in range(1000):
    # random date parts
    year = random.randint(2009, 2025)
    month_num = random.randint(1, 12)
    day = random.randint(1, 28)  # safe range
    month_name = calendar.month_name[month_num]
    date_value = f"{year}-{month_num:02d}-{day:02d} {random.randint(0,23):02d}:{random.randint(0,59):02d}:00"

    # random product info
    product_name = fake.word().capitalize()
    price = round(random.uniform(10, 1000), 2)
    quantity_sold = random.randint(1, 100)
    discounts = round(random.uniform(0, 50), 2)  # percentage
    sales = round(quantity_sold * price, 2)
    revenue = round(sales * (1 - discounts/100), 2)

    # random location
    country = fake.country()
    zip_code = fake.postcode()

    # insert into table
    cursor.execute("""
        INSERT INTO sales_data (date, years, months, days, product_name, quantity_sold, price, sales, discounts, revenue, countries, zip_code)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (date_value, year, month_name, day, product_name, quantity_sold, price, sales, discounts, revenue, country, zip_code))

# save
conn.commit()
print("dummy data, inserted into sales_data")

# close
cursor.close()
conn.close()