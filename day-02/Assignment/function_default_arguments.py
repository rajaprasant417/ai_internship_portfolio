# --- 2. Default Arguments ---
def apply_discount(price: float, discount_percent: float = 10.0) -> float:
    """
    Applies a percentage discount to a price. 
    Defaults to a 10% discount if no percentage is provided.
    """
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount

print("\nProblem 2: Discounts")
print(f"Default 10% off 200: {apply_discount(200)}")
print(f"Custom 25% off 200: {apply_discount(200, 25)}")