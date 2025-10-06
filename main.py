from bank import Bank

def main():
    bank = Bank()
    bank.load_from_file()

    while True:
        print("\n--- Bank Menu ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View Balance")
        print("5. View Transaction History")
        print("6. Save and Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            balance = float(input("Enter initial balance: "))
            acc = bank.create_account(name, balance)
            print(f"Account created. ID: {acc.id}")

        elif choice == "2":
            acc_id = input("Enter account ID: ")
            amount = float(input("Enter deposit amount: "))
            try:
                bank.deposit_to_account(acc_id, amount)
                print("Deposit successful.")
            except ValueError as e:
                print(e)

        elif choice == "3":
            acc_id = input("Enter account ID: ")
            amount = float(input("Enter withdrawal amount: "))
            try:
                bank.withdraw_from_account(acc_id, amount)
                print("Withdrawal successful.")
            except ValueError as e:
                print(e)

        elif choice == "4":
            acc_id = input("Enter account ID: ")
            try:
                details = bank.show_account_details(acc_id)
                print(f"Balance: ₹{details['Balance']:.2f}")
            except ValueError as e:
                print(e)

        elif choice == "5":
            acc_id = input("Enter account ID: ")
            try:
                details = bank.show_account_details(acc_id)
                print("Transaction History:")
                for t in details["Transactions"]:
                    print(f" - {t}")
            except ValueError as e:
                print(e)

        elif choice == "6":
            bank.save_to_file()
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
