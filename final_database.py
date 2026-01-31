import pandas as pd
import sqlite3

# Load orders CSV
orders = pd.read_csv("orders.csv")
print("Orders loaded")
print(orders.head())

# Load users JSON
users = pd.read_json("users.json")
print("Users loaded")
print(users.head())

# Load restaurants from SQL
conn = sqlite3.connect("restaurants.db")

with open("restaurants.sql", "r") as file:
    sql_script = file.read()

conn.executescript(sql_script)

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)
print("Restaurants loaded")
print(restaurants.head())

# Merge orders and users (LEFT JOIN)
orders_users = pd.merge(
    orders,
    users,
    on="user_id",
    how="left"
)

# Merge with restaurants (LEFT JOIN)
final_df = pd.merge(
    orders_users,
    restaurants,
    on="restaurant_id",
    how="left"
)

# Save final dataset
final_df.to_csv("final_food_delivery_dataset.csv", index=False)

print("final_food_delivery_dataset.csv created successfully")