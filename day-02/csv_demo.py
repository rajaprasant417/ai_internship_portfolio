# ============================================================
# csv_demo.py
# Concept: reading structured, row-and-column data
# Requires: sales.csv (created in Part 2, Step 3)
# ============================================================

import csv

total_revenue = 0
row_count = 0

with open(r"AI\ai_internship_portfolio\day-02\sales.csv", "r") as f:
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