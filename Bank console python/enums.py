# enums.py
# An Enum is just a fixed list of named options.
# Instead of typing the string "SAVINGS" everywhere (and risking typos
# like "Savings" or "saving"), we use AccountType.SAVINGS.
# Python checks it for you - if it's not in the list, it's an error.

from enum import Enum

class AccountType(Enum):
    SAVINGS = "SAVINGS"
    CHECKING = "CHECKING"

class TransactionType(Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"