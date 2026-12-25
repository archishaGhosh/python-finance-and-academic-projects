balance = float(1000)
print("Welcome to The Bank!\n")
print(f"Current Balance: ${balance:.2f}")


def menu():
    print()
    print("1. Deposit money")
    print("2. Withdraw money")
    print("3. Check balance")
    print("4. Exit")
    print()


def deposit(bal):
    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            #use raise ValueError when the deposit amount is invalid
            raise ValueError("Deposit must be posotive.")
    except ValueError:
        #return bal instead of an error message here
        print("Error: Please enter a valid number.")
        return bal
    else:
        return bal + amount



def withdraw(bal):
    try:
        amount = float(input("Enter withdrawal amount: "))
        if amount > bal or amount <= 0:
            raise ValueError("Error: Insufficient funds!")
    except ValueError:
        print("Error: Please enter a valid number.")
        return bal
    else:
        return bal - amount


def check_balance(bal):
        return bal
#since dep and withdrawal function prevent invalid transactions
#my balance cannot become negative 

while True:
    menu()
    try:
        choice = int(input("Choose: "))
        match choice:
            case 1:
                balance = deposit(balance)
                print(balance)
            case 2:
                balance =withdraw(balance)
                print(balance)
            case 3:
                balance = check_balance(balance)
                print(balance)
            case 4:
                print("Goodbye!")
                exit()
            case _:
                print("Invalid choice. Please try again")
    except ValueError:
        print("Invalid input. Enter an integer between 1 and 4 ")

