from BankAccount import BankAccount

from datetime import datetime , timedelta

class FixedDepositAccount(BankAccount):
    def __init__(self,account_number:int,
                 account_holder:str,
                 lockin_period = 60,
                 balance:float=0.00):
        self.lockinWithdraw = datetime.now() + timedelta(seconds=lockin_period)
        super().__init__(account_number,account_holder,balance,account_type="Fixed")

    def withdraw(self, amount: float):
        if datetime.now() < self.lockinWithdraw:
            raise ValueError("Cannot withdraw money before lock-in time expires!")
        else:
            super().withdraw(amount)


   

    