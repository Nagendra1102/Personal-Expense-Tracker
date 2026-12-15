
from datetime import date
from storage import load_transactions, save_transactions
from reports import display_financial_summary, monthly_report , category_wise_expenses

transactions = load_transactions()

def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter Amount: "))
            if amount <= 0:
                print("Amount must be greater than 0!")
                continue
            return amount
        except ValueError:
            print("Invalid Input! please enter a numeric value!")

def add_income():
    amount=get_valid_amount()

    category = input("Enter income category: ").strip()
    description = input("Enter description: ").strip()
    if not category or not description:
        print("Category and description cannot be empty!")
        return

    transaction = {
        "id": len(transactions) + 1,
        "type": "income",
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today())
    }

    transactions.append(transaction)

    save_transactions(transactions)


def add_expense():
    amount = get_valid_amount()
    category = input("Enter expense category: ").strip()
    description = input("Enter description: ").strip()
    if not category or not description:
        print("Category and description cannot be empty!")
        return

    transaction = {
        "id": len(transactions) + 1,
        "type": "expense",
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today())
    }

    transactions.append(transaction)

    save_transactions(transactions)



def view_transactions():
    if not transactions:
        print("No transactions available.")
        return

    for transaction in transactions:
        print(transaction)
def update_transaction():
    if not transactions:
        print("No transactions available.")
        return
    try:
        transaction_id = int(input("Enter transaction ID: "))
    except ValueError:
        print("Invalid transaction ID!")
        return
    for transaction in transactions:
        if transaction["id"] == transaction_id:

            print("1. Update Amount")
            print("2. Update Category")
            print("3. Update Description")

            choice = input("Enter your choice: ")

            if choice == "1":
                transaction["amount"] = get_valid_amount()

            elif choice == "2":
                category = input("Enter new category: ").strip()
                if not category:
                    print("Category cannot be empty!")
                    return
                transaction["category"] = category

            elif choice == "3":
                description = input("Enter new description: ").strip()
                if not description:
                    print("Description cannot be empty!")
                    return
                transaction["description"] = description

            else:
                print("Invalid choice!")
                return

            save_transactions(transactions)
            print("Transaction updated successfully!")
            return

    print("Transaction ID not found!")

def delete_transaction():
    if not transactions:
        print("No transactions available!")
        return

    try:
        transaction_id = int(input("Enter transaction ID: "))
    except ValueError:
        print("Invalid transaction ID!")
        return

    for transaction in transactions:
        if transaction["id"] == transaction_id:

            confirm = input(
                "Are you sure you want to delete? (yes/no): "
            )

            if confirm.lower() == "yes":
                transactions.remove(transaction)
                save_transactions(transactions)
                print("Transaction deleted successfully!")
            else:
                print("Deletion cancelled!")

            return

    print("Transaction ID not found!")

def view_transactions():

    if not transactions:
        print("No transactions available!")
        return

    print("\n================ TRANSACTION HISTORY ================")

    print(f"{'ID':<5} {'TYPE':<12} {'AMOUNT':<12} {'CATEGORY':<15} {'DATE':<12}")
    print("-" * 65)

    for transaction in transactions:
        print(
            f"{transaction['id']:<5} "
            f"{transaction['type']:<12} "
            f"{transaction['amount']:<12.2f} "
            f"{transaction['category']:<15} "
            f"{transaction['date']:<12}"
        )

    print("=" * 65)



def display_menu():
    print("\n========== PERSONAL EXPENSE TRACKER ==========")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Update Transactions")
    print("5. Delete Transaction")
    print("6. Financial summary")
    print("7. Monthly Report")
    print("8. Category wise expense Report")
    print("9. Exit")



def main():
    while True:
        display_menu()

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_income()

            elif choice == 2:
                add_expense()

            elif choice == 3:
                view_transactions()

            elif choice == 4:
                update_transaction()

            elif choice == 5:
                delete_transaction()

            elif choice == 6:
                display_financial_summary(transactions)

            elif choice == 7:
                monthly_report(transactions)

            elif choice ==8:
                category_wise_expenses(transactions)

            elif choice == 9:
                print("Thank you for using Expense Tracker!")
                break

            else:
                print("Invalid choice! Please try again.")

        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    main()
