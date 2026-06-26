balance = 50000


def menu():
    print("\n===== ATM =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


def check_balance():
    print(f"Current Balance = {balance}")


def deposit():
    global balance

    amount = int(input("Enter Deposit Amount: "))

    balance = balance + amount

    print("Deposit Successful")


def withdraw():
    global balance

    amount = int(input("Enter Withdraw Amount: "))

    if amount <= balance:
        balance = balance - amount
        print("Please Collect Cash")
    else:
        print("Insufficient Balance")


while True:

    menu()

    choice = input("Choose : ")

    if choice == "1":
        check_balance()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        print("Thank You")
        break

    else:
        print("Invalid Choice")