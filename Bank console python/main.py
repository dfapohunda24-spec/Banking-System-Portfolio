# main.py
# The entry point - runs the console menu and calls into bank.py/account.py.
# This plays the role of a "Controller" in MVC: it takes user input and
# tells the Bank/Account classes what to do, but doesn't hold business logic itself.

from bank import Bank
from enums import AccountType
from exceptions import InsufficientFundsError, InvalidAmountError, InvalidEmailError

def menu():
    bank = Bank()  # one Bank instance holds every account for this run

    while True:
        print("\n1) Create Account  2) Deposit  3) Withdraw  4) View Account  5) History  6) Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                name = input("Name: ")
                email = input("Email: ")
                acc_type = AccountType.SAVINGS if input("Type (S/C): ").upper() == "S" else AccountType.CHECKING
                acc = bank.create_account(name, email, acc_type)
                print(f"Created! Account #: {acc.account_number}")

            elif choice == "2":
                acc = bank.get_account(int(input("Account #: ")))
                acc.deposit(float(input("Amount: ")))
                print("Deposit successful.")

            elif choice == "3":
                acc = bank.get_account(int(input("Account #: ")))
                acc.withdraw(float(input("Amount: ")))
                print("Withdrawal successful.")

            elif choice == "4":
                acc = bank.get_account(int(input("Account #: ")))
                print(f"{acc.owner} | {acc.account_type.value} | Balance: ${acc.get_balance()}")

            elif choice == "5":
                acc = bank.get_account(int(input("Account #: ")))
                for t in acc.get_transactions():
                    print(t)

            elif choice == "6":
                break  # exits the while loop, ends the program

        # Catches OUR custom errors and prints a friendly message
        # instead of a scary Python traceback.
        except (InsufficientFundsError, InvalidAmountError, InvalidEmailError) as e:
            print(f"Error: {e}")
        # Happens if bank.get_account() returned None (account not found)
        # and we then try to call .deposit()/.withdraw() on None.
        except AttributeError:
            print("Error: account not found.")

if __name__ == "__main__":
    # Only runs menu() if this file is executed directly
    # (not if it's imported somewhere else).
    menu()