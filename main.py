from bank import register_user, login, check_balance, deposit, withdraw
from database import create_tables

def main():
    create_tables()
    print("Welcome to the Bank System")
    while True:
        print("\n1. Register  2. Login  3. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            username = input("Username: ")
            password = input("Password: ")
            if register_user(username, password):
                print("Registered successfully!")
            else:
                print("Username already exists.")
        elif choice == '2':
            username = input("Username: ")
            password = input("Password: ")
            user_id = login(username, password)
            if user_id:
                print(f"Welcome {username}!")
                while True:
                    print("\n1. Check Balance  2. Deposit  3. Withdraw  4. Logout")
                    action = input("Choose action: ")
                    if action == '1':
                        balance = check_balance(user_id)
                        print(f"Balance: ${balance:.2f}")
                    elif action == '2':
                        amount = float(input("Deposit amount: "))
                        deposit(user_id, amount)
                        print("Deposit successful.")
                    elif action == '3':
                        amount = float(input("Withdraw amount: "))
                        if withdraw(user_id, amount):
                            print("Withdrawal successful.")
                        else:
                            print("Insufficient funds.")
                    elif action == '4':
                        break
                    else:
                        print("Invalid option.")
            else:
                print("Invalid login credentials.")
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
