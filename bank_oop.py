
# BANK APPLICATION USING OOP

class BankAccount:

    def __init__(self, name, username, password):

        self.name = name
        self.username = username
        self.password = password
        self.balance = 0

    # Deposit
    def deposit(self, amount):

        if amount > 0:

            self.balance += amount

            print("Deposit successful!")
            print("New balance:", self.balance)

        else:
            print("Invalid amount!")

    # Withdraw
    def withdraw(self, amount):

        if amount <= 0:

            print("Invalid amount!")

        elif amount > self.balance:

            print("Insufficient balance!")

        else:

            self.balance -= amount

            print("Withdrawal successful!")
            print("Remaining balance:", self.balance)

    # Check balance
    def check_balance(self):

        print("\nAccount Name:", self.name)
        print("Account Balance:", self.balance)


class Bank:

    def __init__(self):

        self.users = []

    # Sign up
    def signup(self):

        print("\n===== SIGN UP =====")

        name = input("Enter name: ")
        username = input("Create username: ")
        password = input("Create password: ")

        for user in self.users:

            if user.username == username:

                print("Username already exists!")
                return

        new_user = BankAccount(name, username, password)

        self.users.append(new_user)

        print("Account created successfully!")

    # Login
    def login(self):

        print("\n===== LOGIN =====")

        username = input("Enter username: ")
        password = input("Enter password: ")

        for user in self.users:

            if (user.username == username and
                    user.password == password):

                print("Login successful!")
                print("Welcome", user.name)

                self.banking_menu(user)
                return

        print("Invalid username or password!")

    # Banking menu
    def banking_menu(self, user):

        while True:

            print("\n===== BANKING DASHBOARD =====")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Logout")

            choice = input("Select an option: ")

            if choice == "1":

                try:
                    amount = float(input("Enter deposit amount: "))
                    user.deposit(amount)
                except ValueError:
                    print("Enter a valid amount!")

            elif choice == "2":

                try:
                    amount = float(input("Enter withdrawal amount: "))
                    user.withdraw(amount)
                except ValueError:
                    print("Enter a valid amount!")

            elif choice == "3":

                user.check_balance()

            elif choice == "4":

                print("Logged out successfully!")
                break

            else:

                print("Invalid option!")


# CREATE BANK OBJECT
my_bank = Bank()


# MAIN PROGRAM
while True:

    print("\n===== JAY BANK =====")
    print("1. Sign Up")
    print("2. Log In")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        my_bank.signup()

    elif choice == "2":

        my_bank.login()

    elif choice == "3":

        print("Thank you for banking with us!")
        break

    else:

        print("Invalid option!")
