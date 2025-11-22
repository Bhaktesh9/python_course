#Expense tracker Project


expenses = [] #List of all  expenses in form of dictionaries
print("Welcome to Expense Tracker!")

while True:
    print("=====Menu=====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Please enter your choice (1-4): "))
    #Adding Expenses
    if choice ==1:
        date = input("Enter date (YYYY-MM-DD): ")
        category= input("Enter category (eg. Food, Transport): ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))
        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("Expense added successfully.")
    #Viewing all expenses

    elif choice ==2:
        if(len(expenses) == 0):
            print("No expenses recorded yet.")
        else:
            print("Printing expenses: ")
            count = 1
            for expense in expenses:
                print(f"{count}: {expense["date"]}, {expense["category"]}, {expense["description"]},{expense["amount"]}")
                count += 1
                
    #Total expenses
    elif choice ==3:
        total = 0
        for expense in expenses:
            total += expense["amount"]
        print(f"Total Kharcha: {total}")

    elif choice ==4:
        print("Good bye!!!!")
        break
    else:
        print("Invalid choice. Please try again.")

        

