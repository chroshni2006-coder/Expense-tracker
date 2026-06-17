def total_expenses(expenses):
    return sum(expenses.values())


def highest_expense(expenses):
    return max(expenses, key=expenses.get)