# ============================================================
# day1_setup_check.py
# Purpose: confirm Python is installed and working correctly.
# This is a sanity check, NOT machine learning code — that starts Day 2.
# ============================================================

import sys                      # sys lets us inspect the Python interpreter itself
import platform                 # platform tells us which OS we're running on
from datetime import datetime   # we'll timestamp this check

# --- Check 1: which Python version is running? ---
# sys.version returns a long string like "3.12.4 (main, ...) [MSC v.1938 64 bit]".
# We only need the version number, so we split on whitespace and take the first piece.
python_version = sys.version.split()[0]
print(f"✅ Python version detected: {python_version}")

# --- Check 2: which operating system? ---
# Some commands later in the internship differ slightly by OS, so it's worth logging.
print(f"✅ Operating system: {platform.system()} {platform.release()}")

# --- Check 3: a trivial computation, just to prove the interpreter runs end-to-end ---
# f-strings (f"...") are the modern, readable way to embed variables in text (Python 3.6+).
today = datetime.now().strftime("%d %B %Y")
print(f"✅ Setup verified on: {today}")

print("\n🎉 Environment check: PASSED. You're ready for Day 1!")