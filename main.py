import json
from datetime import datetime
#this class is blueprint for all the transactions that are to be recorded
class Transaction:
    def __init__(self, amount, category, transtype, date=None):
        self.amount = amount
        self.category = category
        self.type = transtype 
        self.date = date if date else datetime.now()
        #if date is inserted then it will insert date else system will use its own date

    def __str__(self):
        return f"{self.date} - {self.type.upper()}: {self.category} -> ${self.amount}"
        #this upper line will return date, transactiontype, category and amount for it 

class Budget:
    #this __init__(self) is constructor for class and self is like this
    def __init__(self):
        self.transactions = []

    # This code will add transactions
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        print("Your transaction is added!")

    # Function to delete a transaction b index 
    def delete_transaction(self, index):
        try:
            removed = self.transactions.pop(index)
            print(f"Removed transaction: {removed}")
        except IndexError:
            print("Invalid index! Cannot remove transaction.")

    # View transactions report
    def view_report(self):
        if not self.transactions:
            print("No transactions yet.")
            return 
        total_income = sum(t.amount for t in self.transactions if t.type == 'income')
        total_expense = sum(t.amount for t in self.transactions if t.type == 'expense')
        balance = total_income - total_expense

        print("\n---- Transactions ----")
        for idx, t in enumerate(self.transactions):
            print(f"{idx}. {t}")
        print("---------------------")
        print(f"Total Income: ${total_income}")
        print(f"Total Expenses: ${total_expense}")
        print(f"Balance: ${balance}")

    # Save to JSON
    def save_to_file(self, filename="budget.json"):
        try:
            with open(filename, "w") as f:
                json.dump([t.__dict__ for t in self.transactions], f, indent=4)
            print("Data saved successfully!")
        except Exception as e:
            print(f"Error saving file: {e}")

    # Load from JSON
    def load_from_file(self, filename="budget.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.transactions = [Transaction(**t) for t in data]
            print("Data loaded successfully!")
        except FileNotFoundError:
            print("No previous data found, starting fresh.")
        except Exception as e:
            print(f"Error loading file: {e}")


# ---------- Functions for CLI ----------
def main_menu():
    print("\n---- Budget Manager ----")
    print("1. Add Transaction")
    print("2. Delete Transaction")
    print("3. View Report")
    print("4. Save & Exit")

def get_transaction_input():
    try:
        transtype = input("Type (income/expense): ").strip().lower()
        if transtype not in ['income', 'expense']:
            raise ValueError("Type must be 'income' or 'expense'.")

        category = input("Category: ").strip()
        amount = float(input("Amount: "))
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        return Transaction(amount, category, transtype)
    except ValueError as e:
        print(f"Invalid input: {e}")
        return None


# ---------- Main Loop ----------
def run_budget_manager():
    budget = Budget()
    budget.load_from_file()

    while True:
        main_menu()
        choice = input("Enter choice: ").strip()
        
        if choice == "1":
            t = get_transaction_input()
            if t:
                budget.add_transaction(t)
        elif choice == "2":
            budget.view_report()
            try:
                idx = int(input("Enter transaction index to delete: "))
                budget.delete_transaction(idx)
            except ValueError:
                print("Invalid input! Must be a number.")
        elif choice == "3":
            budget.view_report()
        elif choice == "4":
            budget.save_to_file()
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please select 1-4.")


# ---------- Run Program ----------
if __name__ == "__main__":
    run_budget_manager()
