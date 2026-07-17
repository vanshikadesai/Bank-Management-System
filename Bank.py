import json
import random
from pathlib import Path


class Bank:
    database = "data.json"
    info = {}

    # Load existing data when the class is initialized/loaded
    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                info = json.load(fs)
        else:
            info = {}
    except Exception as err:
        print(f"An exception occurred while loading database: {err}")
        info = {}

    @staticmethod
    def update():
        try:
            with open(Bank.database, "w") as fs:
                json.dump(Bank.info, fs, indent=4)
        except Exception as err:
            print(f"Error saving data: {err}")

    def createaccount(self):
        name = input("Tell your name: ")
        age = int(input("Tell your age: "))
        email = input("Tell your email: ")
        pin = input("Tell your 4-digit PIN: ")

        # Validation
        if age < 18 or len(pin) != 4 or not pin.isdigit():
            print("Sorry! Age must be at least 18 and PIN must be 4 digits.")
            return

        account_no = str(random.randint(10000000, 99999999))

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo": account_no,
            "balance": 0
        }

        # Save account
        Bank.info[account_no] = account
        Bank.update()

        print("\nAccount created successfully!\n")
        for key, value in account.items():
            print(f"{key}: {value}")

    def deposit(self):
        acc = input("Enter Account Number: ")

        if acc in Bank.info:
            amount = int(input("Enter Amount to Deposit: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
                return
            Bank.info[acc]["balance"] += amount
            Bank.update()
            print("Money Deposited Successfully.")
            print("Current Balance:", Bank.info[acc]["balance"])
        else:
            print("Account Not Found!")

    def withdraw(self):
        acc = input("Enter Account Number: ")

        if acc in Bank.info:
            pin = input("Enter PIN: ")

            if Bank.info[acc]["pin"] == pin:
                amount = int(input("Enter Amount to Withdraw: "))

                if amount <= 0:
                    print("Amount must be greater than zero.")
                    return

                if amount <= Bank.info[acc]["balance"]:
                    Bank.info[acc]["balance"] -= amount
                    Bank.update()
                    print("Money Withdrawn Successfully.")
                    print("Remaining Balance:", Bank.info[acc]["balance"])
                else:
                    print("Insufficient Balance!")
            else:
                print("Wrong PIN!")
        else:
            print("Account Not Found!")

    def details(self):
        acc = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        if acc in Bank.info:
            if Bank.info[acc]["pin"] == pin:
                print("\n--- Account Details ---")
                for key, value in Bank.info[acc].items():
                    print(f"{key.capitalize()} : {value}")
            else:
                print("Wrong PIN!")
        else:
            print("Account Not Found!")

    def update_details(self):
        acc = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        if acc in Bank.info:
            if Bank.info[acc]["pin"] == pin:
                print("\n1. Update Name")
                print("2. Update Email")
                print("3. Update PIN")

                choice = int(input("Enter Choice: "))

                if choice == 1:
                    Bank.info[acc]["name"] = input("New Name: ")
                elif choice == 2:
                    Bank.info[acc]["email"] = input("New Email: ")
                elif choice == 3:
                    new_pin = input("New 4-digit PIN: ")
                    if len(new_pin) == 4 and new_pin.isdigit():
                        Bank.info[acc]["pin"] = new_pin
                    else:
                        print("PIN must be 4 digits.")
                        return
                else:
                    print("Invalid choice.")
                    return

                Bank.update()
                print("Details Updated Successfully.")
            else:
                print("Wrong PIN!")
        else:
            print("Account Not Found!")

    def delete_account(self):
        acc = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        if acc in Bank.info:
            if Bank.info[acc]["pin"] == pin:
                del Bank.info[acc]
                Bank.update()
                print("Account Deleted Successfully.")
            else:
                print("Wrong PIN!")
        else:
            print("Account Not Found!")


# Execution Loop
user = Bank()

while True:
    print("\n===== BANK MENU =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Details")
    print("5. Update Details")
    print("6. Delete Account")
    print("7. Exit")

    try:
        choice = int(input("Enter Choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:
        user.createaccount()
    elif choice == 2:
        user.deposit()
    elif choice == 3:
        user.withdraw()
    elif choice == 4:
        user.details()
    elif choice == 5:
        user.update_details()
    elif choice == 6:
        user.delete_account()
    elif choice == 7:
        print("Thank You!")
        break
    else:
        print("Invalid Choice")
        