expenses = []

print("Welcome to Expense Tracker")

while True:
    print("=====MENU=====")
    print("1. Add Expense")
    print("2. View all Expenses")
    print("3. View total amount of Expenses")
    print("4. Exit\n")

    choice = int(input("Please enter your choice (1-4) : "))

    if(choice == 1):
        print("Add Expenses")
        date = input("Enter the date(DD-MM-YYYY) : ")
        category = input("On which category you spent(Food,Travel,Internet,Personal,Miscellaneous....) : ")
        description = input("Add description : ")
        amount = float(input("Enter the amount spended : "))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expenses.append(expense)
        print("Expense added successfully\n")

    elif(choice == 2):
        if(len(expenses) == 0):
            print("No Expenses added. Kindly add some expenses first\n.")
        else:
            print("=====YOUR EXPENSES=====")   
            count = 1
            for i in expenses:
                print(list(i.values()))
                count+=1

    elif (choice == 3):
        print("===== Total amount of expenses =====")
        total = 0
        for i in expenses:
            amt = i["amount"]
            total += amt
        print(total)

    elif(choice == 4):
        print("Thank You for using Expense Tracker") 
        break

    else:
        print("Invalid choice. Choose between 1-4")
