from reports import *

expenses = {}

while True:

    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Highest Expense")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        category = input("Category: ")
        amount = float(input("Amount: "))

        expenses[category] = amount

        with open("expenses.txt", "a") as file:
            file.write(f"{category}|{amount}\n")

        print("Expense Added")

    elif choice == "2":

        for category, amount in expenses.items():
            print(category, ":", amount)

    elif choice == "3":

        print("Total =", total_expenses(expenses))

    elif choice == "4":

        if expenses:
            category = highest_expense(expenses)
            print("Highest Expense:")
            print(category, ":", expenses[category])

    elif choice == "5":

        break

    else:

        print("Invalid Choice")