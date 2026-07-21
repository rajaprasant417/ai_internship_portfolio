# --- 1. Data Cleaning ---
def clean_phone_number(raw: str) -> str:
    """
    Cleans a messy phone number string by removing all non-digit characters.
    Assumes standard 10-digit format and slices the last 10 digits to handle 
    potential country codes (e.g., +91).
    """
    digits_only = "".join(char for char in raw if char.isdigit())
    return digits_only[-10:] # Grabs only the core 10 digits

print("Problem 1: Phone Numbers")
print(clean_phone_number("+91-98765 43210"))
print(clean_phone_number("(987) 654-3210"))
print(clean_phone_number("abc 123-456-7890 xyz"))