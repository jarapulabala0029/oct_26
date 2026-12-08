balance = 0
mini_statement = []


def credit():
    global balance
    try:
        amount = float(input("Enter amount to credit: "))

        if amount <= 0:
            print("please enter a positive amount.")

        else:
            balance += amount 
            mini_statement.append(f"cridited: ${amount}")
            print(f"${amount} credited to your account.")
    except:
        print("error occured enter numerics")

def debit():
    global balance 
    try:
        amount = float(input("enter amount to debit: "))

        if amount <= 0:
            print("please enter the positive amount.")

        elif amount > balance:
            print("insufficient balance.")
        else:
            balance -= amount
            mini_statement.append(f"debited: ${amount}")
            print(f"${amount}debited from your account.")
    except:
        print("enter numerics")

def check_balance():
    print(f" your current balance is: ${balance}")


def menu():
    while True:
        print("\nATM Menu:")
        print("1. credit")
        print("2. debit")
        print("3. balance")
        print("4. mini statement")
        print("5. exit")

        choice = input("enter your choice (1-5): ")
        if choice == '1':
            credit()

        elif choice == '2':
            debit()

        
        elif choice == '3':
            check_balance()

        elif choice == '4':
            def show_mini_statement():
                ...

            show_mini_statement()

        elif choice == '5':
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# Function Calling
menu()

        


