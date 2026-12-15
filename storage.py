import json
import os
FILE_NAME = "expenses.json"
def load_transactions():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            transactions = json.load(file)
            return transactions
    except JSONDecodeError:
        print('ERROR! JSON file is corrupted!')
        return []

def save_transactions(transactions):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(transactions, file, indent=4)
    except OSError as e:
        print(f"Error saving transactions: {e}")

