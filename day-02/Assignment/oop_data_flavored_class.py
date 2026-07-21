# --- 7. OOP: Dataset ---
class Dataset:
    """A wrapper for a list of numerical data, exposing basic statistical methods."""
    
    def __init__(self, data: list):
        if not data:
            raise ValueError("Dataset cannot be empty.")
        self.data = data
        
    def mean(self) -> float:
        """Calculates the average of the dataset."""
        return sum(self.data) / len(self.data)
        
    def max(self) -> float:
        """Finds the maximum value in the dataset."""
        return max(self.data)
        
    def min(self) -> float:
        """Finds the minimum value in the dataset."""
        return min(self.data)
        
    def summary(self):
        """Prints a statistical summary of the dataset."""
        print(f"Dataset Summary -> Mean: {self.mean():.2f} | Max: {self.max()} | Min: {self.min()}")

print("\nProblem 7: Dataset Class")
ds = Dataset([10, 25, 30, 45, 50])
ds.summary()