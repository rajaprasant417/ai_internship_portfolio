# --- 6. OOP: BankAccount ---
class BankAccount:
    """A simple representation of a bank account supporting deposits and guarded withdrawals."""
    
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        self.balance = initial_balance
        
    def deposit(self, amount: float):
        """Adds funds to the account."""
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount} to {self.owner}'s account.")
            
    def withdraw(self, amount: float):
        """Deducts funds if sufficient balance exists, otherwise warns the user."""
        if amount > self.balance:
            print(f"Transaction failed for {self.owner}: Insufficient funds (Balance: ₹{self.balance}).")
        elif amount > 0:
            self.balance -= amount
            print(f"Withdrew ₹{amount} from {self.owner}'s account.")
            
    def get_balance(self) -> float:
        """Returns the current balance."""
        return self.balance

print("Problem 6: Bank Account")
acct1 = BankAccount("Alice", 1000)
acct2 = BankAccount("Bob", 500)

acct1.deposit(500)
acct1.withdraw(2000) # Should fail
acct1.withdraw(300)
acct2.withdraw(500)
print(f"Alice's final balance: ₹{acct1.get_balance()}")
print(f"Bob's final balance: ₹{acct2.get_balance()}")  