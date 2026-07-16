# account.py
# The core of the whole app: what an account IS and what it can DO.

import random
import re
from enums import AccountType, TransactionType
from transaction import Transaction
from exceptions import InsufficientFundsError, InvalidAmountError, InvalidEmailError


def validate_email(email):
    # Simple pattern check: something@something.something
    # re.match returns None if it doesn't match -> "not None" means invalid.
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise InvalidEmailError(f"'{email}' is not a valid email.")


def generate_account_number():
    # Makes a random 9-digit number so each account has a unique ID,
    # similar to how a real bank assigns account numbers.
    return random.randint(100000000, 999999999)


# ---------------------------------------------------------------
# ABSTRACTION: this base class defines WHAT every account can do
# (deposit, withdraw, check balance) without every subclass needing
# to repeat that logic.
#
# ENCAPSULATION: __balance has two underscores, which makes it
# private. Code outside this class cannot do account.__balance = 999;
# it MUST go through deposit()/withdraw()/get_balance(), so we can
# control and validate every change.
# ---------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, email, account_type: AccountType, balance=0):
        validate_email(email)                              # check email is valid first
        self.owner = owner
        self.email = email
        self.account_type = account_type                   # SAVINGS or CHECKING
        self.account_number = generate_account_number()    # unique ID per customer
        self.__balance = balance                            # private balance
        self.__transactions = []                            # private history list

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Deposit must be positive.")
        self.__balance += amount
        self.__transactions.append(Transaction(TransactionType.DEPOSIT, amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal must be positive.")
        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient funds.")
        self.__balance -= amount
        self.__transactions.append(Transaction(TransactionType.WITHDRAW, amount))

    def get_balance(self):
        return self.__balance

    def get_transactions(self):
        return self.__transactions


# ---------------------------------------------------------------
# INHERITANCE: SavingsAccount and CheckingAccount both "extend"
# BankAccount, so they automatically get deposit(), get_balance(),
# get_transactions() etc. for free - no need to rewrite them.
#
# POLYMORPHISM: both classes override withdraw() with their OWN
# version. But whoever calls account.withdraw(amount) doesn't need
# to know or care which type of account it is - the correct version
# runs automatically based on the actual object.
# ---------------------------------------------------------------
class SavingsAccount(BankAccount):
    WITHDRAW_LIMIT = 500  # savings accounts have a per-withdrawal cap

    def withdraw(self, amount):
        if amount > self.WITHDRAW_LIMIT:
            raise InsufficientFundsError("Savings withdrawal limit exceeded.")
        super().withdraw(amount)  # reuse the base class's real logic


class CheckingAccount(BankAccount):
    def withdraw(self, amount):
        # No extra limit - just uses the base class's rules directly.
        super().withdraw(amount)