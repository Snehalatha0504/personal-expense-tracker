# List to store all items
expenses = []

# Load expenses from file when program starts
try:
    with open("expenses.txt", "r") as file:
        for line in file:
            category, amount, date, description = line.strip().split(",")
            expenses.append({
                "category": category,
                "amount": float(amount),
                "date": date,
                "description": description
            })
except FileNotFoundError:
    pass


# Infinite loop to keep showing menu
while True:

    # Display Menu
    print("\n--- Expenses Tracker ---")
    print("1. Add Expense")
    print("2. View all expenses")
    print("3. View total expenses")
    print("4. View Category-wise total")
    print("5. Exit")

    # Take user choice
    choice = input("Enter your choice (1-5): ")

    # OPTION 1: ADD EXPENSE
    if choice == "1":
        category = input("Enter expense category: ")
        amount = float(input("Enter expense amount: "))
        date = input("Enter expense date (DD/MM/YYYY): ")
        description = input("Enter expense description: ")

        expense = {
            "category": category,
            "amount": amount,
            "date": date,
            "description": description
        }

        expenses.append(expense)

        # Save to file
        with open("expenses.txt", "a") as file:
            file.write(f"{category},{amount},{date},{description}\n")

        print("Expense added successfully!")

    # OPTION 2: VIEW ALL EXPENSES
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            print("\n--- Expense List ---")
            for expense in expenses:
                print(f"Category: {expense['category']}")
                print(f"Amount: {expense['amount']}")
                print(f"Date: {expense['date']}")
                print(f"Description: {expense['description']}")
                print("----------------------")

    # OPTION 3: VIEW TOTAL EXPENSE
    elif choice == "3":
        total = 0
        for expense in expenses:
            total += expense["amount"]

        print("Total Expense:", total)

    # OPTION 4: CATEGORY-WISE TOTAL
    elif choice == "4":
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            category_totals = {}

            for expense in expenses:
                category = expense["category"]
                amount = expense["amount"]

                if category in category_totals:
                    category_totals[category] += amount
                else:
                    category_totals[category] = amount

            print("\n--- Category-wise Summary ---")
            for category, total in category_totals.items():
                print(f"{category}: {total}")

    # OPTION 5: EXIT
    elif choice == "5":
        print("Exiting the program. Goodbye!")
        break

    # INVALID OPTION
    else:
        print("Invalid option. Please try again.")
