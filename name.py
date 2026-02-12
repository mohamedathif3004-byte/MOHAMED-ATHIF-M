balance = 5000
while True:
print("\n===== ATM MENU =====")
print("1. Balance Enquiry")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Exit")
choice = int(input("Enter your option: "))
if choice == 1:
print("Available Balance = Rs.", balance)
elif choice == 2:
deposit_amount = float(input("Enter amount to deposit: "))
balance += deposit_amount
print("Deposit completed successfully!")
elif choice == 3:
withdraw_amount = float(input("Enter amount to withdraw: "))
if withdraw_amount <= balance:
balance -= withdraw_amount
print("Transaction successful! Please take your cash.")
else:
print("Sorry! Insufficient funds.")
elif choice == 4:
print("Exiting... Thank you for using ATM Service!")
break
else:
print("Invalid selection! Please try again.")
