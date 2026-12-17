# Bank Account Management System
# Using classes and inheritance

OVERDRAFT_LIMIT = 2000
INTEREST_RATE = 0.05


class BankAccount:

    account_type = "Bank Account"

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def display(self):
        print("\n--------------------------------")
        print("Account Number :", self.acc_no)
        print("Account Holder :", self.name)
        print("Account Type   :", self.account_type)
        print(f"Balance        : Rs. {self.balance:.2f}")
        print("--------------------------------")

    # how much money can be taken out
    def available_amount(self):
        return self.balance

    def deposit(self):
        amount = get_amount("Enter amount to deposit (0 to cancel): ")

        if amount == 0:
            print("Deposit cancelled.")
            return

        self.balance += amount
        print(f"\nRs. {amount:.2f} deposited successfully!")
        self.display()

    def withdrawal(self):
        print(f"\nYou can withdraw up to Rs. {self.available_amount():.2f}")

        while True:
            amount = get_amount("Enter amount to withdraw (0 to cancel): ")

            if amount == 0:
                print("Withdrawal cancelled.")
                return

            if amount <= self.available_amount():
                break

            print("You don't have enough balance. Try a smaller amount.")

        self.balance -= amount
        print(f"\nRs. {amount:.2f} withdrawn successfully!")
        self.display()


class SavingsAccount(BankAccount):

    account_type = "Savings Account"

    def add_interest(self):
        interest = self.balance * INTEREST_RATE
        self.balance += interest
        print(f"\nInterest of Rs. {interest:.2f} added!")
        self.display()


class CurrentAccount(BankAccount):

    account_type = "Current Account"

    # current account can also use the overdraft
    def available_amount(self):
        return self.balance + OVERDRAFT_LIMIT


# keeps asking until the user types a proper number
def get_amount(message):
    while True:
        text = input(message).strip()

        try:
            amount = float(text)
        except ValueError:
            print("Please type numbers only, for example 500")
            continue

        # this also rejects negative numbers, inf and nan
        if 0 <= amount < float("inf"):
            return amount

        print("Please enter 0 or a positive number.")


def find_account(accounts, acc_no):
    for account in accounts:
        if account.acc_no == acc_no:
            return account
    return None


def create_account(accounts):
    print("\n--- Create New Account ---")

    while True:
        acc_no = input("Enter new account number: ").strip()

        if acc_no == "":
            print("Account number cannot be empty.")
        elif find_account(accounts, acc_no):
            print("This account number is already taken.")
        else:
            break

    while True:
        name = input("Enter account holder name: ").strip()

        if name != "":
            break

        print("Name cannot be empty.")

    balance = get_amount("Enter opening balance: ")

    print("\n1. Savings Account (earns 5% interest)")
    print("2. Current Account (Rs. 2000 overdraft)")

    while True:
        choice = input("Choose account type (1 or 2): ").strip()

        if choice == "1":
            account = SavingsAccount(acc_no, name, balance)
            break
        elif choice == "2":
            account = CurrentAccount(acc_no, name, balance)
            break

        print("Please type 1 or 2.")

    accounts.append(account)
    print("\nAccount created successfully!")
    account.display()


def display_all_accounts(accounts):
    if not accounts:
        print("\nNo accounts yet. Choose option 1 to create one.")
        return

    print(f"\nTotal accounts: {len(accounts)}")

    for account in accounts:
        account.display()


# asks for the account number and returns that account
def select_account(accounts):
    if not accounts:
        print("\nNo accounts yet. Choose option 1 to create one.")
        return None

    acc_no = input("\nEnter account number: ").strip()
    account = find_account(accounts, acc_no)

    if account is None:
        print("Account not found. Choose option 2 to see all accounts.")

    return account


def show_menu():
    print("\n====================================")
    print("    BANK ACCOUNT MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Create New Account")
    print("2. Display All Accounts")
    print("3. Search Account")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Add Savings Interest")
    print("7. Exit")


def main():
    accounts = []

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            create_account(accounts)

        elif choice == "2":
            display_all_accounts(accounts)

        elif choice == "3":
            account = select_account(accounts)
            if account:
                account.display()

        elif choice == "4":
            account = select_account(accounts)
            if account:
                account.display()
                account.deposit()

        elif choice == "5":
            account = select_account(accounts)
            if account:
                account.display()
                account.withdrawal()

        elif choice == "6":
            account = select_account(accounts)
            if account:
                if isinstance(account, SavingsAccount):
                    account.add_interest()
                else:
                    print("Interest is only for savings accounts.")

        elif choice == "7":
            print("\nThank you for banking with us. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please type a number from 1 to 7.")

        # pause so the output can be read before the menu comes again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
