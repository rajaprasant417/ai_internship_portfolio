# --- 5. Dict Comprehension (Salary Filter) ---
employees = [
    {"name": "Alice", "salary": 28000},
    {"name": "Bob", "salary": 45000},
    {"name": "Charlie", "salary": 32000},
    {"name": "Diana", "salary": 25000}
]
high_earners = {emp['name']: emp['salary'] for emp in employees if emp['salary'] > 30000}
print(f"\nProblem 5: High Earners\n{high_earners}")