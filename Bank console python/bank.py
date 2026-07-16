# bank.py
# Manages ALL accounts in one place. Think of this as the "brain" that
# keeps track of who has which account, so main.py doesn't have to.

from enums import AccountType
from account import SavingsAccount, CheckingAccount

class Bank:
    def __init__(self):
        # Dictionary: key = account_number, value = the Account object.
        # Dictionaries give instant lookup by number instead of
        # searching through a list every time.
        self.accounts = {}

    def create_account(self, owner, email, account_type: AccountType, balance=0):
        # Decide which class to build based on the enum passed in.
        if account_type == AccountType.SAVINGS:
            acc = SavingsAccount(owner, email, account_type, balance)
        else:
            acc = CheckingAccount(owner, email, account_type, balance)

        self.accounts[acc.account_number] = acc  # store it for later lookup
        return acc

    def get_account(self, account_number):
        # .get() returns None if not found, instead of crashing.
        return self.accounts.get(account_number)