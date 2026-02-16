# ATM Machine Program (Python 3)

balance = 10000
pin = 1234

print("🏧 Welcome to ATM Machine")

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:
    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your Balance is: ₹", balance)

        elif choice == 2:
            amount = int(input("Enter amount to deposit: ₹"))
            balance += amount
            print("Money Deposited Successfully!")
            print("Updated Balance: ₹", balance)

        elif choice == 3:
            amount = int(input("Enter amount to withdraw: ₹"))
            if amount <= balance:
                balance -= amount
                print("Please collect your cash.")
                print("Remaining Balance: ₹", balance)
            else:
                print("Insufficient Balance!")

        elif choice == 4:
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid choice! Try again.")

else:
    print("Wrong PIN! Access Denied.")
