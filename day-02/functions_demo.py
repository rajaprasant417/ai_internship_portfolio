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