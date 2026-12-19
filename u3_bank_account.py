# Name: <Your Name> | Roll No: <Your Roll No> | Unit 3 | Q3.1
# Multi-Account Banking Application


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0):
        self._acc_no = acc_no          # protected
        self.holder = holder
        self.__balance = balance       # private
        self.history = []
        BankAccount.total_accounts += 1

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited {amount}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return False
        if amount > self.__balance:  # overdraft protection
            print("Insufficient balance. Overdraft not allowed.")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew {amount}")
        return True

    def transfer(self, other, amount):
        if self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f"Transferred {amount} to {other.acc_no}")
            other.history.append(f"Received {amount} from {self.acc_no}")
            return True
        return False

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6


accounts = {}


def get_account(prompt):
    no = input(prompt)
    if no not in accounts:
        print("Account not found.")
    return accounts.get(no)


while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance 6.History 7.Set Rate 8.Exit")
    ch = input("Choice: ")
    if ch == "1":
        no = input("New 6-digit account number: ")
        if not BankAccount.is_valid_acc_no(no) or no in accounts:
            print("Invalid or duplicate account number.")
        else:
            accounts[no] = BankAccount(no, input("Holder name: "), float(input("Opening balance: ")))
            print("Account created. Total accounts:", BankAccount.total_accounts)
    elif ch in ("2", "3", "5", "6"):
        acc = get_account("Account number: ")
        if acc:
            if ch == "2": acc.deposit(float(input("Amount: ")))
            elif ch == "3": acc.withdraw(float(input("Amount: ")))
            elif ch == "5": print("Balance:", acc.get_balance())
            else: print(*acc.history, sep="\n") if acc.history else print("No transactions.")
    elif ch == "4":
        src = get_account("From account: ")
        dst = get_account("To account: ")
        if src and dst:
            src.transfer(dst, float(input("Amount: ")))
    elif ch == "7":
        BankAccount.set_interest_rate(float(input("New interest rate %: ")))
        print("Interest rate now", BankAccount.interest_rate)
    elif ch == "8":
        break
    else:
        print("Invalid choice.")
