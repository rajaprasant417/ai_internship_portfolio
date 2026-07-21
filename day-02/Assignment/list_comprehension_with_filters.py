# --- 4. List Comprehension with Filter (Out of Stock) ---
products = [
    {"name": "Laptop", "stock": 5},
    {"name": "Mouse", "stock": 0},
    {"name": "Keyboard", "stock": 0},
    {"name": "Monitor", "stock": 2}
]
out_of_stock = [prod['name'] for prod in products if prod['stock'] == 0]
print(f"\nProblem 4: Out of Stock\n{out_of_stock}")