# Expense Tracker Project

expensesList = [] #list of expanses in form of dictionary
print("Welcome to Expense Tracker: ")
while True:
    print("\n")
    print("="*12 + "Menu" + "=" * 12)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total shopping")
    print("4. Exit")
    print("="*28)
    print("\n")

    choice = int(input("Please Enter Your Choice: "))

#Add Expense
    if(choice == 1):
        date = input("On which date was the expense made? : ")
        category = input("What type of expense was it? : ")
        description = input("Enter a description: ")
        amount = float(input("Enter the amount:"))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount" : amount
        }

        expensesList.append(expense)
        print("\nDONE bro. Expense is added successfully")

#2. Veiw all expenses
    elif(choice == 2):
        if (len(expensesList) == 0):
            print("No Expenses Added.")
        else:
            print("========= All Expanse List ==========")
        count = 1
        for i in expensesList:
            print(f"Kharch no. {count} -> {i["date"]}, {i["category"]},{i["description"]},{i["amount"]}")
            count += 1

#3View Total Shopping
    elif(choice == 3):
        total = 0
        for i in expensesList:
            total = total  + i["amount"]
        print("\n Total khrcha = ", total)

#4 EXIT
    elif(choice == 4):
        print("Thanks for visiting my app")
        break
    else:
        print("INVALID choice, Try again...")


