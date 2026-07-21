# ============================================================
# json_demo.py
# Concept: reading and writing nested, structured data — the format
#          virtually every API (including the LLM APIs you'll use
#          in Week 4) speaks
# Requires: student.json (created in Part 2, Step 3)
# ============================================================

import json

# --- Reading a JSON file ---
with open(r"AI\ai_internship_portfolio\day-02\student.json", "r") as f:
    # json.load() converts JSON text straight into Python dicts/lists
    data = json.load(f)

# Nested fields work exactly like nested dictionaries — because that's
# precisely what json.load() handed us.
print(f"Student: {data['name']}")
print(f"Python marks: {data['subjects']['python']}")

# --- Modifying the data in memory ---
data["internship"]["company"] = "NIELIT AI Internship Program"
data["internship"]["start_date"] = "2026-07-15"

# --- Writing it back out as a NEW JSON file ---
with open(r"AI\ai_internship_portfolio\day-02\student_updated.json", "w") as f:
    # indent=2 makes the output human-readable instead of one long line
    json.dump(data, f, indent=2)

print("\nUpdated record saved to student_updated.json")