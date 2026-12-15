from datetime import datetime
def calculate_total_income(transactions):
    total_income = 0
    for transaction in transactions:
        if transaction["type"]=="income":
            total_income += transaction["amount"]
    return total_income
def calculate_total_expense(transactions):
    total_expense = 0
    for transaction in transactions:
        if transaction["type"]=="expense":
            total_expense += transaction["amount"]
    return total_expense
def calculate_balance(transactions):
    income=calculate_total_income(transactions)
    expense=calculate_total_expense(transactions)
    return income-expense
def display_financial_summary(transactions):
    income=calculate_total_income(transactions)
    expense=calculate_total_expense(transactions)
    balance=calculate_balance(transactions)
    print("\n ========Financial Report=========")
    print(f"Total Income   : Rs. {income:.2f}")
    print(f"Total Expense   : Rs. {expense:.2f}")
    print(f"Available Balance     : Rs. {balance:.2f}")
    print("=======================================")
def monthly_report(transactions):
    month=input("Enter month: (MM) ")
    year=input("Enter year: (YYYY) ")
    try:
        datetime.strptime(month + year, "%m%Y")
    except ValueError:
        print("Invalid month or year!")
        return

    monthly_transactions = []
    for transaction in transactions:
        transaction_date = datetime.strptime(
            transaction["date"], "%Y-%m-%d"
        )

        if transaction_date.month == int(month) and transaction_date.year == int(year):
            monthly_transactions.append(transaction)

    if not monthly_transactions:
        print("No transactions found for this month.")
        return

    print("\n========== MONTHLY REPORT ==========")

    income = calculate_total_income(monthly_transactions)
    expenses = calculate_total_expense(monthly_transactions)

    print(f"Month: {month}/{year}")
    print(f"Total Income: Rs. {income:.2f}")
    print(f"Total Expenses: Rs. {expenses:.2f}")
    print(f"Balance: Rs. {income - expenses:.2f}")

    print("====================================")

def category_wise_expenses(transactions):
    category_totals={}
    for transaction in transactions:
        if transaction["type"]=="expense":
            category = transaction["category"]
            amount = transaction["amount"]
            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount
    if not category_totals:
        print("No expenses records found!")
        return
    print("\n====== CATEGORY-WISE EXPENSE REPORT ======")

    for category, amount in category_totals.items():
        print(f"{category}: Rs. {amount:.2f}")

    print("==========================================")



