from CurrentAccount import CurrentAccount
from BankAccount import BankAccount
from SavingsAccount import SavingsAccount
from FixedDepositAccount import FixedDepositAccount
from Bank import Bank 

if __name__ == "__main__":
    bank = Bank("Vinesh Bank")

    ### BankAccount
    bank_account = BankAccount(account_number=2111, account_holder="Vinesh S R", balance=1000)
    bank.add_account(bank_account)

    ### SavingsAccount
    savings = SavingsAccount(account_number=2112, account_holder="Vinesh S R", balance=1000, interest_rate=10)
    bank.add_account(savings)
    savings.apply_interest()
    print(savings)

    ### CurrentAccount
    current = CurrentAccount(account_number=1234, account_holder="Vinesh S R", balance=1100, overdraft_limit=500)
    bank.add_account(current)

    ### FixedDepositAccount
    fixed = FixedDepositAccount(account_number=211, account_holder="Vinesh S R", balance=1000, lockin_period=10)
    bank.add_account(fixed)
    fixed.deposit(500)

    ### Attempt withdrawals
    try:
        fixed.withdraw(200)
    except ValueError as e:
        print("Fixed Deposit Withdrawal Failed:", e)

    try:
        current.withdraw(1200)
        print("Current Account Withdrawal Successful")
    except ValueError as e:
        print("Current Account Withdrawal Failed:", e)

    try:
        savings.withdraw(500)
        print("Savings Account Withdrawal Successful")
    except ValueError as e:
        print("Savings Account Withdrawal Failed:", e)

    ### Transfer funds
    try:
        bank.transfer_funds(savings, current, 200)
        print("Transfer Successful!")
    except ValueError as e:
        print("Transfer Failed:", e)

    print("Final Balances:")
    for acc in [bank_account, savings, current, fixed]:
        print(acc)
        print("x-x-"*5)
