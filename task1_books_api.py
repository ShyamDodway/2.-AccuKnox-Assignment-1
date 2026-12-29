import requests 
import sqlite3

### fetch the book data

API_URL = "https://openlibrary.org/subjects/science_fiction.json"

response = requests.get(API_URL, timeout=15)

response.raise_for_status()

data = response.json()

books = data.get("works", [])

# Step 2: Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Step 3: Create books table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        publication_year INTEGER,
        UNIQUE(title, author, publication_year)
    )
""")

# Step 4: Insert book records
for book in books[:20]:
    title = book.get("title", "Unknown")
    
    authors = book.get("authors", [])
    author = authors[0].get("name", "Unknown") if authors else "Unknown"

    year = book.get("first_publish_year")

    cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, year))

# Step 5: Save changes
connection.commit()

# Step 6: Retrieve and display stored books
cursor.execute("""
    SELECT title, author, publication_year
    FROM books
""")

records = cursor.fetchall()

print("\nBOOKS RETRIEVED FROM SQLITE DATABASE\n")

for record in records:
    print(f"Title: {record[0]}")
    print(f"Author: {record[1]}")
    print(f"Publication Year: {record[2]}")
    print("-" * 50)

connection.close()
