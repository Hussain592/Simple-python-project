# bank.py

accounts = {}  # Dictionary to store accounts

def create_account():
    name = input("Enter your name: ")
    balance = float(input("Enter initial deposit: "))
    accounts[name] = balance
    print(f"Account created for {name} with balance ${balance}")

def deposit():
    name = input("Enter your name: ")
    if name in accounts:
        amount = float(input("Enter deposit amount: "))
        accounts[name] += amount
        print(f"Deposited ${amount}. New balance: ${accounts[name]}")
    else:
        print("Account not found!")

def withdraw():
    name = input("Enter your name: ")
    if name in accounts:
        amount = float(input("Enter withdrawal amount: "))
        if amount <= accounts[name]:
            accounts[name] -= amount
            print(f"Withdrew ${amount}. New balance: ${accounts[name]}")
        else:
            print("Insufficient balance!")
    else:
        print("Account not found!")

def main():
    while True:
        print("\n1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
