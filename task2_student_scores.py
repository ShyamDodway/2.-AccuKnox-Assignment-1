
import requests
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Fetch data from API
API_URL = "https://jsonplaceholder.typicode.com/users"

response = requests.get(API_URL, timeout=15)
response.raise_for_status()

users = response.json()

# Step 2: Prepare student score data
students = []

for user in users:
    students.append({
        "student_name": user["name"],
        "score": (user["id"] * 8) + 20
    })

# Step 3: Convert data into DataFrame
df = pd.DataFrame(students)

# Step 4: Calculate average score
average_score = df["score"].mean()

print("\nSTUDENT TEST SCORES\n")
print(df.to_string(index=False))

print(f"\nAverage Score: {average_score:.2f}")

# Step 5: Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    df["student_name"],
    df["score"]
)

plt.axhline(
    average_score,
    linestyle="--",
    label=f"Average: {average_score:.2f}"
)

plt.xlabel("Student Name")
plt.ylabel("Test Score")
plt.title("Student Test Scores")
plt.xticks(rotation=45, ha="right")
plt.legend()
plt.tight_layout()

# Step 6: Save and display chart
plt.savefig("student_scores.png")
plt.show()
