# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-16 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected by convention
        self.holder = holder
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = [f"Opening balance: {opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 16

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.transaction_history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance; overdraft prevented.")
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"{self._account_number} | {self.holder} | Balance: Rs. {self.__balance:.2f}")

accounts = {}
while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Show account 6.Transaction history 7.Update interest rate 8.Exit")
    try:
        choice = int(input("Choice: "))
        if choice == 1:
            number = input("Account number (6-16 digits): ")
            holder = input("Account holder: ")
            balance = float(input("Opening balance: "))
            if number in accounts:
                print("Account already exists.")
            else:
                accounts[number] = BankAccount(number, holder, balance)
                print("Account created.")
        elif choice in (2, 3, 4, 5, 6):
            number = input("Account number: ")
            if number not in accounts:
                print("Account not found.")
                continue
            account = accounts[number]
            if choice == 2:
                account.deposit(float(input("Amount: ")))
            elif choice == 3:
                account.withdraw(float(input("Amount: ")))
            elif choice == 4:
                receiver_number = input("Receiver account number: ")
                if receiver_number not in accounts:
                    print("Receiver not found.")
                    continue
                account.transfer(accounts[receiver_number], float(input("Amount: ")))
                print("Transfer successful.")
            elif choice == 5:
                account.display()
            else:
                print("\n".join(account.transaction_history))
        elif choice == 7:
            BankAccount.update_interest_rate(float(input("New annual interest rate (%): ")))
            print("Interest rate updated.")
        elif choice == 8:
            break
        else:
            print("Invalid choice.")
    except (ValueError, TypeError) as error:
        print("Error:", error)
print("Total accounts created:", BankAccount.total_accounts)
