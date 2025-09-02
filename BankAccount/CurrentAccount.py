from BankAccount import BankAccount
class CurrentAccount (BankAccount):
    def __init__(self,account_number:int,
                 account_holder:str,balance = 0.00,
                 overdraft_limit:float=0.00):

        super().__init__(account_type="Current",
                         account_number=account_number,
                         account_holder=account_holder,
                         balance=balance)
        
        self.overdraft_limit=overdraft_limit

    def withdraw(self, amount:float):
        if amount <= 0:
            print("Enter Valid Amount")
        elif self.balance - amount < -self.overdraft_limit:
            print("Overdraft limit exceeded.")
        else:
            self.balance -= amount
            print(f"New balance after Overdraft: {self.get_balance()}")
  