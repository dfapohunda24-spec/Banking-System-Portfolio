# transaction.py
# Stores ONE record every time money moves (a deposit or withdrawal).
# This is what will later become a row in the "transactions" SQL table.

from datetime import datetime

class Transaction:
    def __init__(self, txn_type, amount):
        self.txn_type = txn_type          # DEPOSIT or WITHDRAW (from enums.py)
        self.amount = amount              # how much money moved
        self.created_at = datetime.now()  # timestamp: exact moment this happened

    def __str__(self):
        # __str__ controls what print(transaction) shows on screen.
        return f"[{self.created_at:%Y-%m-%d %H:%M}] {self.txn_type.value}: ${self.amount}"