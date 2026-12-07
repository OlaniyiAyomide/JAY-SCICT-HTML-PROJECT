
# FUNCTION-BASED BANK APPLICATION

users = []


# SIGN UP FUNCTION
def signup():

    print("\n===== CREATE ACCOUNT =====")

    name = input("Enter your name: ")
    username = input("Create username: ")
    password = input("Create password: ")

    # Check if username already exists
    for user in users:

        if user["username"] == username:
            print("Username already exists!")
            return

    # Create new user
    new_user = {
        "name": name,
        "username": username,
        "password": password,
        "balance": 0
    }

    users.append(new_user)

    print("Account created successfully!")


# LOGIN FUNCTION
def login():

    print("\n===== LOGIN =====")

    username = input("Enter username: ")
    password = input("Enter password: ")

    for user in users:

        if (user["username"] == username and
                user["password"] == password):

            print("Login successful!")
            print("Welcome", user["name"])

            bank_menu(user)
            return

    print("Invalid username or password!")


# DEPOSIT FUNCTION
def deposit(user):

    amount = float(input("Enter amount to deposit: "))

    if amount > 0:

        user["balance"] += amount

        print("Deposit successful!")
        print("New balance:", user["balance"])

    else:
        print("Invalid deposit amount!")


# WITHDRAW FUNCTION
def withdraw(user):

    amount = float(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Invalid withdrawal amount!")

    elif amount > user["balance"]:
        print("Insufficient balance!")

    else:

        user["balance"] -= amount

        print("Withdrawal successful!")
        print("Remaining balance:", user["balance"])


# CHECK BALANCE FUNCTION
def check_balance(user):

    print("\n===== ACCOUNT BALANCE =====")
    print("Account Name:", user["name"])
    print("Balance:", user["balance"])


# BANK MENU
def bank_menu(user):

    while True:

        print("\n===== BANKING MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Logout")

        choice = input("Select an option: ")

        if choice == "1":

            deposit(user)

        elif choice == "2":

            withdraw(user)

        elif choice == "3":

            check_balance(user)

        elif choice == "4":

            print("Logged out successfully!")
            break

        else:

            print("Invalid option!")


# MAIN PROGRAM
while True:

    print("\n===== WELCOME TO JAY BANK =====")
    print("1. Sign Up")
    print("2. Log In")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        signup()

    elif choice == "2":

        login()

    elif choice == "3":

        print("Thank you for banking with us!")
        break

    else:

        print("Invalid choice!")
