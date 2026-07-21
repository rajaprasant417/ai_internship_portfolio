# Day 2 — Python Refresher: Functions, Comprehensions, OOP & File Handling for Data Work

*Week 1 · Day 2 of 35 · Foundations Phase · 3.5 hours*

---

## 📘 Part 1: Concept & Theory (Simplified Mastery)

### 2.1 Functions — The Building Blocks of Every Data Pipeline

A function is a small, named, reusable piece of logic: give it input, it gives you output, and it does exactly **one job**. Think of a function like a kitchen appliance — you don't need to know how a blender's motor works internally; you just put ingredients in and get juice out. Every real data pipeline (including the ML pipelines you'll build starting Week 2) is really just several small functions chained together:

```mermaid
flowchart LR
    A["📥 Raw Data<br/>messy, inconsistent"] --> B["clean_price()"]
    B --> C["normalize_score()"]
    C --> D["📤 Clean Data<br/>ready for analysis"]
```

Two ideas worth internalizing today:
- **Parameters** are the ingredients you hand a function.
- **Default arguments** (like `max_score=100` below) let a function work sensibly even when the caller doesn't specify everything — one less thing to remember every time you call it.

### 2.2 Comprehensions — Python's "One-Line Transformation" Superpower

A comprehension is Python's shorthand for "for each raw item, do this transformation, and optionally only keep it if this condition holds" — all on one line. It's the single most "Pythonic" habit you can build today.

| | Traditional `for` loop | Comprehension |
|---|---|---|
| **Lines needed** | 3–4 | 1 |
| **Readability at a glance** | You must trace the loop to know the result | The intent is visible immediately |
| **Best for** | Complex, multi-step logic | Simple transforms and filters |
| **Example** | `result = []`<br>`for x in items:`<br>`    result.append(x*2)` | `result = [x*2 for x in items]` |

**Analogy:** a comprehension is a factory assembly line described in a single sentence: *"for each raw item on the belt, apply this transformation, and only keep it if it passes inspection."*

### 2.3 OOP Basics — Why Nearly Every AI Library Is Built This Way

This is the most important concept today, because **everything you touch for the rest of this internship is object-oriented**: `model.fit(X, y)` in Week 2, `df.groupby("column")` in Pandas, `layer.compile()` in TensorFlow (Week 3) — all of it follows the exact pattern you're about to build yourself.

- A **class** is a *blueprint* — it defines what data an object holds and what it can do.
- An **object** (or *instance*) is one actual "thing" built from that blueprint.
- `self` inside a class means *"this particular object"* — it's how each object keeps its own separate data instead of sharing one global copy.

```
        CLASS (the blueprint)
        ┌─────────────────────┐
        │   class Student:    │
        │     name            │
        │     marks           │
        │     .average()      │
        └─────────────────────┘
                   │
      ┌────────────┼────────────┐
      ▼            ▼             ▼
 ┌──────────┐ ┌──────────┐  ┌──────────┐
 │  OBJECT  │ │  OBJECT  │  │  OBJECT  │
 │ "Ananya" │ │ "Vikram" │  │  "Zara"  │
 │ [88,92]  │ │ [35,40]  │  │ [76,60]  │
 └──────────┘ └──────────┘  └──────────┘
   (each object is independent — changing
    Ananya's marks never affects Vikram's)
```

When you later write `model = LogisticRegression()` and then `model.fit(X, y)` — `model` is an object, `.fit()` is a *method*, exactly like `.average()` below. Today you build a miniature version of that exact pattern by hand, so it stops feeling like magic later.

### 2.4 File I/O — How Data Survives After Your Program Ends

A running Python program has a "memory" that vanishes the instant it stops — like a person's short-term memory. To make anything permanent, you must explicitly write it to a **file**, which lives on disk independently of whether your program is running. Reading a file is how a *future* run of your program (or a different program entirely) can pick up where the last one left off.

### 2.5 JSON & CSV — The Two Universal Languages of Data Exchange

| Aspect | CSV | JSON |
|---|---|---|
| **Structure** | Flat — rows and columns, like a spreadsheet | Nested — key/value pairs that can contain other key/value pairs or lists |
| **Best for** | Tabular data: sales records, student lists, sensor logs | Hierarchical data: API responses, configuration, nested records |
| **Python module** | `csv` | `json` |
| **You'll meet it again in...** | Every dataset you download from Kaggle (Weeks 2–5) | Every LLM API response you'll parse in Week 4 |

---

## 🛠️ Part 2: Setup & Resource Guide

> **No new `pip install` needed today either.** `csv` and `json` are both part of Python's standard library — nothing to download. Library installs resume Day 3 (NumPy).

### Step 1 — Organize Today's Work
Inside your `ai-internship-portfolio` repo from Day 1, create a new folder to keep each day's work separate and easy for a recruiter to browse later:
```bash
cd ai-internship-portfolio
mkdir day-02
cd day-02
```

### Step 2 — Where to Write Today's Code
VS Code is the better home for today specifically — you'll be creating several small `.py` files, and a real code editor (not a notebook) is the more natural fit for that kind of work. Open the `ai-internship-portfolio` folder in VS Code (`File → Open Folder`).

### Step 3 — Create Two Sample Data Files
Two of today's demos need real data to work with. Create these two files inside your `day-02` folder exactly as shown.

**`sales.csv`:**
```csv
product,quantity,price
Notebook,50,40
Pen,120,10
Backpack,15,650
Water Bottle,30,120
Charger Cable,45,199
```

**`student.json`:**
```json
{
  "student_id": "BCA2026-041",
  "name": "Ananya Sharma",
  "semester": 4,
  "subjects": {
    "python": 88,
    "database_management": 76,
    "statistics": 91
  },
  "internship": {
    "company": "TBD",
    "domain": "AI/ML"
  }
}
```

---

## 💻 Part 3: Code Implementation & Verification

### 3.1 Functions

```python
# ============================================================
# functions_demo.py
# Concept: functions — the building blocks of data pipelines
# ============================================================

def clean_price(price_str):
    """
    Takes a messy price string like '$1,299.00' and returns a clean float.
    Docstrings (this triple-quoted text) document what a function does —
    professional code always has them.
    """
    # .replace() removes characters we don't want, one at a time
    cleaned = price_str.replace("$", "").replace(",", "")
    # float() converts the cleaned string into an actual number
    return float(cleaned)


def normalize_score(score, max_score=100):
    """
    Converts any score to a percentage out of max_score.
    max_score=100 is a DEFAULT argument — callers can omit it,
    and Python will use 100 automatically.
    """
    return round((score / max_score) * 100, 2)


# --- Using the functions ---
price = clean_price("$1,299.00")
print(f"Cleaned price: {price}")

percentage_1 = normalize_score(45, 50)     # explicit max_score
percentage_2 = normalize_score(88)          # uses the default max_score=100
print(f"45/50 as a percentage: {percentage_1}%")
print(f"88/100 as a percentage: {percentage_2}%")
```

**Expected output:**
```
Cleaned price: 1299.0
45/50 as a percentage: 90.0%
88/100 as a percentage: 88.0%
```

### 3.2 Comprehensions

```python
# ============================================================
# comprehensions_demo.py
# Concept: comprehensions — Python's one-line transformation syntax
# ============================================================

celsius_temps = [20, 25, 30, 35, 40]

# --- The traditional way ---
fahrenheit_traditional = []
for c in celsius_temps:
    fahrenheit_traditional.append((c * 9/5) + 32)

# --- The Pythonic way: a list comprehension ---
# Read it as: "for each c in celsius_temps, compute (c * 9/5) + 32"
fahrenheit_comprehension = [(c * 9/5) + 32 for c in celsius_temps]

print(f"Traditional:   {fahrenheit_traditional}")
print(f"Comprehension: {fahrenheit_comprehension}")

# --- A comprehension WITH a filter condition ---
students = [
    {"name": "Ananya", "marks": 88},
    {"name": "Vikram", "marks": 45},
    {"name": "Zara", "marks": 76},
]
# Read it as: "the name, for each student, but ONLY IF marks > 60"
passed_names = [s["name"] for s in students if s["marks"] > 60]
print(f"Students above 60: {passed_names}")

# --- A dict comprehension: building a lookup table in one line ---
products = ["Notebook", "Pen", "Backpack"]
prices = [40, 10, 650]
# zip() pairs up the two lists element-by-element
price_lookup = {product: price for product, price in zip(products, prices)}
print(f"Price lookup: {price_lookup}")
```

**Expected output:**
```
Traditional:   [68.0, 77.0, 86.0, 95.0, 104.0]
Comprehension: [68.0, 77.0, 86.0, 95.0, 104.0]
Students above 60: ['Ananya', 'Zara']
Price lookup: {'Notebook': 40, 'Pen': 10, 'Backpack': 650}
```

### 3.3 OOP Basics

```python
# ============================================================
# oop_demo.py
# Concept: classes and objects — the pattern behind EVERY library
#          you'll use for the rest of this internship
# ============================================================

class Student:
    """A blueprint for representing one student's record."""

    def __init__(self, name, marks):
        # __init__ runs automatically the moment a new Student is created.
        # 'self' means "this particular student" — it's how each object
        # keeps its own separate name and marks instead of sharing one copy.
        self.name = name
        self.marks = marks   # a list of marks, e.g. [88, 92, 76]

    def average(self):
        """A method: a function that belongs to the class."""
        return round(sum(self.marks) / len(self.marks), 2)

    def has_passed(self, passing_average=40):
        return self.average() >= passing_average


# --- Creating three separate objects from the ONE Student blueprint ---
student_1 = Student("Ananya", [88, 92, 76])
student_2 = Student("Vikram", [35, 40, 28])
student_3 = Student("Zara", [76, 60, 82])

# Looping over a list of OBJECTS — this exact pattern shows up everywhere
# in data work: a list of model results, a list of dataset rows, etc.
for student in [student_1, student_2, student_3]:
    status = "PASSED" if student.has_passed() else "FAILED"
    print(f"{student.name}: average = {student.average()} → {status}")
```

**Expected output:**
```
Ananya: average = 85.33 → PASSED
Vikram: average = 34.33 → FAILED
Zara: average = 72.67 → PASSED
```

### 3.4 File I/O

```python
# ============================================================
# file_io_demo.py
# Concept: reading and writing files — how data survives after
#          your program stops running
# ============================================================

log_entries = [
    "Day 2 started",
    "Functions section complete",
    "Comprehensions section complete",
]

# --- Writing to a file ---
# "w" mode means "write": creates the file if it doesn't exist, or
# OVERWRITES it if it does. Use "a" (append) to add without erasing.
with open("progress_log.txt", "w") as f:
    for entry in log_entries:
        f.write(entry + "\n")   # \n adds a line break after each entry

# 'with' automatically closes the file when this block ends, even if
# an error happens partway through — always prefer it over manually
# calling f.close().

# --- Reading the file back ---
with open("progress_log.txt", "r") as f:
    contents = f.read()

print("File contents:")
print(contents)
```

**Expected output:**
```
File contents:
Day 2 started
Functions section complete
Comprehensions section complete
```
A new file, `progress_log.txt`, will also appear in your `day-02` folder — open it to confirm it matches.

### 3.5 CSV Handling

```python
# ============================================================
# csv_demo.py
# Concept: reading structured, row-and-column data
# Requires: sales.csv (created in Part 2, Step 3)
# ============================================================

import csv

total_revenue = 0
row_count = 0

with open("sales.csv", "r") as f:
    # DictReader reads each row as a dictionary, using the header row
    # as keys — much easier to work with than plain lists of values.
    reader = csv.DictReader(f)

    for row in reader:
        # Every value from a CSV arrives as a STRING, even if it looks
        # like a number. Forgetting to convert is one of the most common
        # beginner bugs — we convert explicitly before doing math.
        quantity = int(row["quantity"])
        price = float(row["price"])

        line_total = quantity * price
        total_revenue += line_total
        row_count += 1

        print(f"{row['product']}: {quantity} × ₹{price} = ₹{line_total}")

average_sale = total_revenue / row_count
print(f"\nTotal revenue: ₹{total_revenue}")
print(f"Average line-item value: ₹{round(average_sale, 2)}")
```

**Expected output:**
```
Notebook: 50 × ₹40.0 = ₹2000.0
Pen: 120 × ₹10.0 = ₹1200.0
Backpack: 15 × ₹650.0 = ₹9750.0
Water Bottle: 30 × ₹120.0 = ₹3600.0
Charger Cable: 45 × ₹199.0 = ₹8955.0

Total revenue: ₹25505.0
Average line-item value: ₹5101.0
```

### 3.6 JSON Handling

```python
# ============================================================
# json_demo.py
# Concept: reading and writing nested, structured data — the format
#          virtually every API (including the LLM APIs you'll use
#          in Week 4) speaks
# Requires: student.json (created in Part 2, Step 3)
# ============================================================

import json

# --- Reading a JSON file ---
with open("student.json", "r") as f:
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
with open("student_updated.json", "w") as f:
    # indent=2 makes the output human-readable instead of one long line
    json.dump(data, f, indent=2)

print("\nUpdated record saved to student_updated.json")
```

**Expected output:**
```
Student: Ananya Sharma
Python marks: 88

Updated record saved to student_updated.json
```

---

## 📝 Part 4: Examples & Assignments

### Worked Examples

**Example 1 — The Same Comprehension, Three Ways**

| Type | Code | Result |
|---|---|---|
| List | `[x*2 for x in [1,2,3]]` | `[2, 4, 6]` |
| Set | `{x*2 for x in [1,2,3]}` | `{2, 4, 6}` (no duplicates, unordered) |
| Dict | `{x: x*2 for x in [1,2,3]}` | `{1: 2, 2: 4, 3: 6}` |

Same underlying pattern, three different container types — only the brackets and the `key: value` shape change.

**Example 2 — When a Class Beats a Plain Dictionary**

```python
# As a dictionary — the logic to compute an average lives SEPARATELY
# from the data, and has to be rewritten everywhere it's needed:
student_dict = {"name": "Ananya", "marks": [88, 92, 76]}
avg = sum(student_dict["marks"]) / len(student_dict["marks"])

# As a class — the logic travels WITH the data. Call .average() on
# any Student, anywhere in your codebase, and it always works the
# same way:
student_obj = Student("Ananya", [88, 92, 76])
avg = student_obj.average()
```
This is exactly why `model.fit()` is a method instead of a standalone function — the logic and the data it needs stay bundled together.

### Today's Assignments — 10 Applied Python Problems

Create all 10 solutions inside your `day-02` folder (one file per problem, e.g. `problem_01.py` … `problem_10.py`).

1. **Function — data cleaning:** Write `clean_phone_number(raw)` that takes a messy string like `"+91-98765 43210"` or `"(987) 654-3210"` and returns just the 10 digits, no symbols or spaces. Test it on three different messy formats.
2. **Function — default arguments:** Write `apply_discount(price, discount_percent=10)` returning the discounted price. Call it once using the default and once overriding it to 25%.
3. **List comprehension:** Given a list of exam scores out of 100, use a list comprehension (calling a small helper function inside it) to produce letter grades: `'A'` if ≥90, `'B'` if ≥75, `'C'` if ≥60, else `'F'`.
4. **List comprehension with filter:** Given a list of product dictionaries (`name`, `stock`), use a comprehension to list only the names of products with `stock == 0` — an "out of stock" report.
5. **Dict comprehension:** Given a list of employee dictionaries (`name`, `salary`), build a `name → salary` dictionary containing **only** employees earning above ₹30,000 — combine the transform and the filter in one comprehension.
6. **OOP — build your own class:** Create a `BankAccount` class with a `balance`, and methods `.deposit(amount)`, `.withdraw(amount)` (refuses the withdrawal if funds are insufficient — print a message instead of crashing), and `.get_balance()`. Create two accounts and simulate a few transactions on each.
7. **OOP — a data-flavored class:** Create a `Dataset` class wrapping a list of numbers, with `.mean()`, `.max()`, `.min()`, and a `.summary()` method that prints all three. This is a direct preview of `.fit()` / `.predict()`-style objects coming in Week 2.
8. **File I/O:** Write `save_experiment_log(experiment_name, accuracy)` that **appends** a line like `"2026-07-16 | Model: LogisticRegression | Accuracy: 0.91"` to `experiments.log` every time it's called. Call it three times with different fake results, then read and print the whole file.
9. **CSV handling:** Using `sales.csv`, write code that finds and prints only the **single highest-revenue** product (`quantity × price`) — not the total this time, the maximum.
10. **JSON handling:** Using `student.json`, loop through the `subjects` dictionary and print each subject with a pass/fail label (pass = marks ≥ 40). Then write a new file, `student_report.json`, containing just `{"name": ..., "overall_result": "PASS"/"FAIL"}`, where `overall_result` is `"FAIL"` if *any* subject failed.

**Submission:** once all 10 are working, stage and commit them as a single, well-described commit, then push:
```bash
git add day-02/
git commit -m "Day 2: 10 applied Python problems (functions, comprehensions, OOP, file I/O, CSV/JSON)"
git push
```

**Milestone check:** no mini-project or capstone today — but problems 6 and 7 (your `BankAccount` and `Dataset` classes) are the first hand-built objects that *behave* like the ML models you'll be calling from Week 2 onward. Keep them; you'll recognize the pattern instantly later.

---

## 💡 Part 5: Tips, Tricks & Notes

### Pro-Tips
- **If a comprehension needs more than one `if`, or you have to squint to read it — stop.** Write it as a regular `for` loop instead. Readability beats cleverness, always.
- **`json.load` / `json.dump`** work with **file objects** (what `open()` gives you). **`json.loads` / `json.dumps`** — note the trailing **"s"** — work with plain **strings**. Mixing these up is the single most common JSON bug beginners hit.
- Give every function and class a **docstring** (the triple-quoted string right under the `def`/`class` line), even for practice problems. It costs seconds now and is exactly what professional codebases expect.

### Common Beginner Mistakes (and Fixes)

| Mistake | Symptom | Fix |
|---|---|---|
| Forgetting `self` as a method's first parameter | `TypeError: method() takes 0 positional arguments but 1 was given` | Every method inside a class needs `self` as its first parameter — Python passes the object in automatically |
| Writing `name` instead of `self.name` inside a method | `NameError: name 'name' is not defined` | Any attribute set in `__init__` must be accessed via `self.` everywhere else in the class |
| Doing math on a value straight from `csv.DictReader` | `TypeError: unsupported operand type(s) for *: 'str' and 'str'` | CSV values are always strings — explicitly wrap them in `int(...)` or `float(...)` before calculating |
| Opening a file in `"w"` mode when you meant to only read it | Your existing file's contents silently vanish | Use `"r"` to read, `"a"` to append, and reserve `"w"` for when you genuinely want to overwrite |
| A comprehension that's supposed to filter returns nothing | Empty list `[]` with no error at all | Check your `if` condition separately, printed on its own line, before folding it back into the comprehension |

### Industry Notes
- Live coding interviews for junior roles very often include **exactly** a comprehension question or a "design a small class" question — today's practice maps directly onto the first 15 minutes of a typical technical screen.
- The `Dataset` class you built in Problem 7 isn't a toy. Real production ML code is full of small custom classes wrapping data with methods like `.fit()` and `.transform()` — you already know the shape of that code; from Week 2 you're just applying it to real algorithms.

---

**Day 2 complete.** You've refreshed the four Python patterns — functions, comprehensions, OOP, and file/data handling — that every single day for the rest of this internship builds directly on top of.
