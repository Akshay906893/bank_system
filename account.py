import uuid

class Account:
    def __init__(self, name, balance=0.0, id=None, transactions=None):
        self.id = id or str(uuid.uuid4())
        self.name = name
        self.balance = balance
        self.transactions = transactions or []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self.transactions.append(f"Deposited ₹{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        self.transactions.append(f"Withdrew ₹{amount:.2f}")

    def get_balance(self):
        return self.balance

    def get_history(self):
        return self.transactions

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "transactions": self.transactions
        }

    @staticmethod
    def from_dict(data):
        return Account(
            name=data["name"],
            balance=data["balance"],
            id=data["id"],
            transactions=data["transactions"]
        )
