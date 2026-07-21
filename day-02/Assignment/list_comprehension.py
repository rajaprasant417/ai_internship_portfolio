# --- 3. List Comprehension (Letter Grades) ---
def get_letter_grade(score: int) -> str:
    """Helper function to convert a numerical score to a letter grade."""
    if score >= 90: return 'A'
    if score >= 75: return 'B'
    if score >= 60: return 'C'
    return 'F'

scores = [95, 82, 60, 45, 100, 74]
grades = [get_letter_grade(score) for score in scores]
print(f"\nProblem 3: Grades\nScores: {scores} -> Grades: {grades}")