from BankAccount import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self,account_number:int,account_holder:str,interest_rate:float|int,balance:float=0.00):
        super().__init__(account_number,account_holder,balance,account_type="Savings")
        self.interest_rate = interest_rate

    def apply_interest(self):
        self.balance+=(self.balance * (self.interest_rate/100))
        print(f"New Balance After {self.interest_rate}% interest: {self.get_balance()}")

