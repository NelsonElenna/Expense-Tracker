# Simple Expense Tracker
# Saves my spending to a file and shows where the money goes.

import csv
from datetime import date

FILE_NAME = "expenses.csv"


def add_expense():
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please type a number, like 2500")
        return

    if not 0 < amount < 1000000000:
        print("That amount doesn't look right.")
        return

    # lower() so that "Food" and "food" count as the same thing
    category = input("Category (food, transport...): ").strip().lower()
    today = date.today()

    # "a" means append, so old expenses are not erased
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([today, amount, category])

    print("Saved!")


def read_expenses():
    expenses = []
    try:
        with open(FILE_NAME, newline="") as file:
            for row in csv.reader(file):
                # skip any heading line
                if row[0] != "date":
                    expenses.append(row)
    except FileNotFoundError:
        pass  # nothing has been saved yet
    return expenses


def view_expenses():
    expenses = read_expenses()
    if len(expenses) == 0:
        print("No expenses yet.")

    for row in expenses:
        print(row[0], "|", row[1], "|", row[2])


def show_summary():
    totals = {}
    grand_total = 0

    for row in read_expenses():
        amount = float(row[1])
        category = row[2]

        if category in totals:
            totals[category] = totals[category] + amount
        else:
            totals[category] = amount

        grand_total = grand_total + amount

    for category in totals:
        print(category, ":", totals[category])
    print("Total:", grand_total)


# Keep showing the menu until I choose to quit
while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Summary")
    print("4. Quit")
    choice = input("Choose 1-4: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_summary()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Invalid choice, try again.")
