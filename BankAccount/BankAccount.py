from typing import Literal

class BankAccount:
    def __init__(self, account_number:int, account_holder:str, balance:float=0.00,
                 account_type:Literal["Savings","Current","Fixed"]="Savings"):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.account_type = account_type

    def deposit(self, amount:float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount:float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.balance < amount:
            raise ValueError("Insufficient Balance")
        self.balance -= amount

    def get_balance(self) -> float:
        return self.balance

    def __repr__(self):
        return (f"\nAccount Holder: {self.account_holder}"
                f"\nAccount Number: {self.account_number}"
                f"\nType: {self.account_type}"
                f"\nBalance: {self.balance:.2f}\n")