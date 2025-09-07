from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, name, number, principal, years):
        self.__name = name
        self.__number = number
        self._principal = principal
        self._years = years

    def get_name(self):
        return self.__name

    def get_number(self):
        return self.__number

    @abstractmethod
    def calculate_interest(self):
        pass

    def total_amount(self):
        return self._principal + self.calculate_interest()

class SBAccount(Account):
    def calculate_interest(self):
        return (self._principal * 4.0 * self._years) / 1

class RDAccount(Account):
    def __init__(self, name, number, monthly_amount, years, months):
        total = monthly_amount * months
        super().__init__(name, number, total, years)
        self._months = months

    def calculate_interest(self):
        return (self._principal * 6.5 * self._years) / 1

class PPFAccount(Account):
    def calculate_interest(self):
        return (self._principal * 7.5 * self._years) / 1

def print_account_details(account):
    print("\n----- Account Summary -----")
    print(f"Name: {account.get_name()}")
    print(f"Number: {account.get_number()}")
    print(f"Principal: {account._principal}")
    print(f"Years: {account._years}")
    print(f"Interest Earned: {account.calculate_interest():.2f}")
    print(f"Total Amount: {account.total_amount():.2f}")
    print("----------------------------")

def main():
    print("Welcome to Post Office Banking")
    print("1. Savings Bank (SB) Account")
    print("2. Recurring Deposit (RD) Account")
    print("3. Public Provident Fund (PPF) Account")
    choice = int(input("Enter choice: "))
    name = input("Enter your name: ")
    number = input("Enter your account number: ")

    if choice == 1:
        principal = float(input("Enter principal amount: "))
        years = int(input("Enter number of years: "))
        account = SBAccount(name, number, principal, years)
    elif choice == 2:
        monthly = float(input("Enter monthly deposit: "))
        years = int(input("Enter number of years: "))
        months = int(input("Enter number of months: "))
        account = RDAccount(name, number, monthly, years, months)
    elif choice == 3:
        principal = float(input("Enter principal amount: "))
        years = int(input("Enter number of years: "))
        account = PPFAccount(name, number, principal, years)
    else:
        print("Invalid choice.")
        return

    print_account_details(account)

main()
