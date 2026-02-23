try:
    balance = 100000

    amount = int(input("Enter amount to withdraw: "))

    if amount > balance:
        raise ValueError("Insufficient Funds!")

    balance -= amount
    print("Transaction Successful")
    print("Remaining Balance:", balance)

except ValueError as ve:
    print("Error:", ve)

except Exception as e:
    print("Unexpected Error:", e)

finally:
    print("Thank you for using ATM")