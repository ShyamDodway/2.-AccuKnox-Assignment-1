
## Project Overview

This repository contains my solutions for Assignment 1 of the AI Security Engineer Trainee selection process at AccuKnox.

The assignment demonstrates Python programming, REST API integration, JSON and CSV data processing, SQLite database operations, and data visualization.

## Technologies Used

- Python
- Requests – REST API integration
- SQLite3 – Database management
- Pandas – Data processing
- Matplotlib – Data visualization

## Project Tasks

### Task 1: Fetch Book Data from REST API and Store in SQLite

**File:** `task1_books_api.py`

- Integrated the Open Library Science Fiction API.
- Used the HTTP GET method to fetch book information.
- Processed the JSON response to extract book titles, authors, and publication years.
- Created a SQLite database and books table.
- Inserted book records using parameterized SQL queries.
- Retrieved and displayed stored records.

**API Endpoint:**

https://openlibrary.org/subjects/science_fiction.json

**Database:** `books.db`

### Task 2: Fetch Student Data, Calculate Average and Generate a Bar Chart

**File:** `task2_student_scores.py`

- Retrieved user information from a REST API.
- Generated sample test scores programmatically using user IDs.
- Used Pandas to organize the data and calculate the average score.
- Created a bar chart using Matplotlib.
- Displayed the average score as a horizontal reference line.
- Saved the chart as `student_scores.png`.

**API Endpoint:**

https://jsonplaceholder.typicode.com/users

**Note:** The API provides user information, not actual student test scores. Sample scores are generated programmatically for demonstration purposes.

### Task 3: Read CSV Data and Store It in SQLite

**File:** `task3_csv_to_sqlite.py`

- Created a CSV file containing user information.
- Read the CSV file using Pandas.
- Connected to an SQLite database.
- Inserted CSV records into a database table using Pandas `to_sql()`.
- Retrieved and displayed the stored records using an SQL query.

**Input File:** `users.csv`

**Database:** `users.db`

## Project Structure

```text
AccuKnox-Assignment-1/
│
├── task1_books_api.py
├── task2_student_scores.py
├── task3_csv_to_sqlite.py
├── users.csv
├── student_scores.png
├── books.db              (generated when Task 1 runs)
├── users.db              (generated when Task 3 runs)
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ShyamDodway/2.-AccuKnox-Assignment-1.git
```

### 2. Navigate to the project directory

```bash
cd 2.-AccuKnox-Assignment-1
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

Run each task independently:

**Task 1 – Book API and SQLite**

```bash
python task1_books_api.py
```

**Task 2 – Student Scores and Visualization**

```bash
python task2_student_scores.py
```

**Task 3 – CSV to SQLite**

```bash
python task3_csv_to_sqlite.py
```

## Expected Outputs

- Task 1: Book records displayed in the terminal and stored in `books.db`.
- Task 2: Student names, sample scores, average score, and a generated `student_scores.png` chart.
- Task 3: CSV records displayed in the terminal and stored in `users.db`.

## Key Learning Outcomes

Through this assignment, I gained practical experience in:

- Consuming external REST APIs using Python.
- Understanding and processing JSON responses.
- Handling HTTP errors.
- Performing database operations using SQLite.
- Reading and processing CSV files using Pandas.
- Calculating statistical summaries.
- Visualizing data using Matplotlib.
- Organizing Python code into separate modules.

## Author

**Shyam Dodway**

GitHub: https://github.com/ShyamDodway
