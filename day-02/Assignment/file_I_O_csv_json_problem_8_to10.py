import csv
import json
from datetime import datetime

# ==========================================
# SETUP: Creating dummy files for testing
# ==========================================
with open('sales.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["product", "quantity", "price"])
    writer.writerow(["Laptop", "2", "50000"])
    writer.writerow(["Mouse", "50", "500"])
    writer.writerow(["Server", "1", "120000"])

dummy_student = {
    "name": "Ravi",
    "subjects": {"Math": 85, "Physics": 38, "Chemistry": 72}
}
with open('student.json', 'w') as f:
    json.dump(dummy_student, f)
# ==========================================


# --- 8. File I/O: Append to Log ---
def save_experiment_log(experiment_name: str, accuracy: float):
    """Appends a timestamped log entry to experiments.log."""
    date_str = datetime.now().strftime("%Y-%m-%d")
    log_entry = f"{date_str} | Model: {experiment_name} | Accuracy: {accuracy}\n"
    
    with open("experiments.log", "a") as log_file:
        log_file.write(log_entry)

print("Problem 8: Appending Logs")
save_experiment_log("LogisticRegression", 0.91)
save_experiment_log("RandomForest", 0.94)
save_experiment_log("NeuralNet", 0.98)

with open("experiments.log", "r") as log_file:
    print(log_file.read().strip())


# --- 9. CSV Handling: Highest Revenue ---
print("\nProblem 9: CSV Highest Revenue")
max_revenue = 0
top_product = ""

with open("sales.csv", "r") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        revenue = int(row['quantity']) * float(row['price'])
        if revenue > max_revenue:
            max_revenue = revenue
            top_product = row['product']

print(f"Top Product: {top_product} (Revenue: ₹{max_revenue})")


# --- 10. JSON Handling: Student Report ---
print("\nProblem 10: JSON Report")
with open("student.json", "r") as json_file:
    student = json.load(json_file)

overall_pass = True

print(f"Results for {student['name']}:")
for subject, marks in student['subjects'].items():
    passed = marks >= 40
    status = "PASS" if passed else "FAIL"
    print(f"- {subject}: {status} ({marks})")
    
    if not passed:
        overall_pass = False

# Write the final report
report = {
    "name": student['name'],
    "overall_result": "PASS" if overall_pass else "FAIL"
}

with open("student_report.json", "w") as report_file:
    json.dump(report, report_file, indent=4)

print("Saved to student_report.json.")