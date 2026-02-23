# Function to create account
def create_account(name, balance=0):
    print(f"Account created for {name}")
    return {"name": name, "balance": balance}

# Function to deposit money
def deposit(account, amount):
    account["balance"] += amount
    print(f"Deposited ₹{amount}. New Balance: ₹{account['balance']}")

# Function to withdraw money
def withdraw(account, amount):
    if amount > account["balance"]:
        print("Insufficient Balance!")
    else:
        account["balance"] -= amount
        print(f"Withdrawn ₹{amount}. Remaining Balance: ₹{account['balance']}")

# Main Program
acc1 = create_account("Krithika", 5000)
deposit(acc1, 100000)
withdraw(acc1, 5000)
withdraw(acc1, 7000)