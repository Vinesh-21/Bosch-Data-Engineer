from BankAccount import BankAccount

class Bank:
    def __init__(self,name:str):
        self.name = name
        self.accounts ={}
    
    def transfer_funds(self,from_account:BankAccount,to_account:BankAccount,amount:float):
        if from_account.account_number not in self.accounts or to_account.account_number not in self.accounts:
             print("One of the accounts not in the Bank")
             return
        
        try:
            from_account.withdraw(amount)
            to_account.deposit(amount)
        except ValueError as e:
            print(e)

    def add_account(self,account:BankAccount):
        self.accounts[account.account_number] = account
