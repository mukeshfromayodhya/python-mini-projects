#Customer information inputs
customer_name = input("Enter customer's name: ")
acc_balance = float(input("Enter customer's account balance: "))

#logic
for i in range(1,4):
    withdrawl_amount = int(input(f"Enter withdrawling amount: "))
    print(f"This is your {i} attempts.")
    if acc_balance > 0 and 0 < withdrawl_amount <= acc_balance:
        acc_balance -= withdrawl_amount
        print(f"You are successfully withdrwling amount is {withdrawl_amount}rs.\nyour remaining balance is{acc_balance}rs.")
        
        break
    else:
        print(f"you can't withdrawl amount due to minimum account balance in you {i} attempsts.")
        
else:
    print("Your account is temprorily locked due to exceed withdrawling attempts.")