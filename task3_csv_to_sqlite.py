import pandas as pd
import sqlite3

# Read CSV file
df = pd.read_csv("users.csv")

# Connect to SQLite database
conn = sqlite3.connect("users.db")

# Insert CSV data into SQLite table
df.to_sql("users", conn, if_exists="replace", index=False)

# Display inserted records
result = pd.read_sql_query("SELECT * FROM users", conn)

print("\nUSER DATA STORED IN SQLITE\n")
print(result)

conn.close()
print("\nData inserted successfully!")