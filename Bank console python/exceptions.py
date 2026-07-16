# exceptions.py
# Custom exceptions = our own named errors.
# Instead of a generic "Exception" that just says something went wrong,
# these give the exact reason, which makes debugging (and interviews) easier.

class InsufficientFundsError(Exception):
    # Raised when someone tries to withdraw more money than they have.
    pass

class InvalidAmountError(Exception):
    # Raised when someone tries to deposit/withdraw a negative or zero amount.
    pass

class InvalidEmailError(Exception):
    # Raised when the email doesn't match a basic valid format.
    pass