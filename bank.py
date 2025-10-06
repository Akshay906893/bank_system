import json
import os
from account import Account

class Bank:
    def __init__(self):
        self.accounts = []

    def create_account(self, name, initial_balance=0.0):
        account = Account(name, initial_balance)
        self.accounts.append(account)
        return account

    def find_account_by_id(self, account_id):
        for acc in self.accounts:
            if acc.id == account_id:
                return acc
        return None

    def deposit_to_account(self, account_id, amount):
        acc = self.find_account_by_id(account_id)
        if acc:
            acc.deposit(amount)
        else:
            raise ValueError("Account not found.")

    def withdraw_from_account(self, account_id, amount):
        acc = self.find_account_by_id(account_id)
        if acc:
            acc.withdraw(amount)
        else:
            raise ValueError("Account not found.")

    def show_account_details(self, account_id):
        acc = self.find_account_by_id(account_id)
        if acc:
            return {
                "Name": acc.name,
                "Balance": acc.get_balance(),
                "Transactions": acc.get_history()
            }
        else:
            raise ValueError("Account not found.")

    def save_to_file(self, filename="bank.json"):
        with open(filename, "w") as f:
            json.dump([acc.to_dict() for acc in self.accounts], f, indent=4)

    def load_from_file(self, filename="bank.json"):
        if not os.path.exists(filename) or os.path.getsize(filename) == 0:
            # No data to load
            return
        with open(filename, "r") as f:
            data = json.load(f)
            self.accounts = [Account.from_dict(acc) for acc in data]
