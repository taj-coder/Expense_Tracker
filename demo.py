from typing import List, Dict
import json
import os
from datetime import datetime

# 
class Expense:
    def __init__(self, amount: float, category: str, description: str, date: str) -> None:
        self.amount = amount 
        self.category = category
        self.description = description 
        self.date = date

    def to_dict(self) -> Dict:       
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @staticmethod
    def from_dict(data: Dict) -> "Expense":
        return Expense(
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data["date"]
        )
# 
# LOGIC
class ExpenseTracker:
    def __init__(self, file_name: str = "demo1.json") -> None:
        self.file_name = file_name
        self.expenses: List[Expense] = []
        self.load_expenses()

    def load_expenses(self) -> None:
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                try:
                    data = json.load(file)
                    self.expenses = [Expense.from_dict(item) for item in data]
                except json.JSONDecodeError:
                    self.expenses = []

    def save_expenses(self) -> None:
        with open(self.file_name, "w") as file:
            json.dump([exp.to_dict() for exp in self.expenses], file, indent=4)

    def add_expenses(self, expense: Expense) -> None:
        self.expenses.append(expense)
        self.save_expenses()

    def display_header(self):
        print(f"\n{'ID':<3} | {'AMOUNT':<8} | {'CATEGORY':<20} | {'DESCRIPTION':<30} | {'DATE'} ")
        print("-" * 60)

    def view_expenses(self, expense_list=None) -> None:
        target_list = expense_list if expense_list is not None else self.expenses
        if not target_list:
            print("No expenses found!\n")
            return
        
        self.display_header()
        for i, exp in enumerate(target_list, start=1):
            print(f"\n {i:<3} | {exp.amount:<8} | {exp.category:<20} | {exp.description:<30} | {exp.date}")
# 

# MONTHLY
    def view_monthly_summary(self) -> None:
        if not self.expenses:
            print("No data available \n")
            return
# MONTH GROUP
        monthly_data = {}
        for exp in self.expenses:
            try:
                # Extract from the date
                month_key = datetime.strptime(exp.date, "%Y-%m-%d").strftime("%Y-%m")
                if month_key not in monthly_data:
                    monthly_data[month_key] = 0
                monthly_data[month_key] += exp.amount
            except ValueError:
                continue # Skip invalid date 

        print("\n=== Monthly Total Spending ===")
        for month, total in sorted(monthly_data.items(), reverse=True):
            print(f"\n {month}: Rs.{total:.2f}")

# SPECIFIC MONTH
    def view_by_month(self, target_month: str) -> None:
        filtered = [exp for exp in self.expenses if exp.date.startswith(target_month)]
        
        if not filtered:
            print(f"\n No expenses found for {target_month}")
        else:
            print(f"\n--- Expenses for {target_month} ---")
            self.view_expenses(filtered)
            total = sum(exp.amount for exp in filtered)
            print("-" * 60)
            print(f"\n MONTHLY TOTAL: Rs.{total:.2f}")

    def delete_expenses(self, index: int) -> None:
        if 0 <= index < len(self.expenses):
            del self.expenses[index]
            self.save_expenses()
            print("DELETED SUCCESSFULLY!\n")
        else:
            print("INVALID INDEX!!\n")

# 
def main() -> None:
    tracker = ExpenseTracker()
    
    while True:
        print("\n === Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Monthly Totals")
        print("4. View Detailed Month (YYYY-MM)")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                description = input("Enter description: ")
                date = input("Enter date (YYYY-MM-DD): ")
                datetime.strptime(date, "%Y-%m-%d")
                
                expense = Expense(amount, category, description, date)
                tracker.add_expenses(expense)
                print("Expense added successfully!\n")
            except ValueError:
                print("Invalid input! Ensure amount is a number and date is YYYY-MM-DD.\n")

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            tracker.view_monthly_summary()

        elif choice == "4":
            month_input = input("Enter month (YYYY-MM): \n")
            tracker.view_by_month(month_input)

        elif choice == "5":
            tracker.view_expenses()
            try:
                index = int(input("Enter index to delete: \n")) - 1
                tracker.delete_expenses(index)
            except ValueError:
                print("Invalid input! \n")

        elif choice == "6":
            print("Good Bye! \n")
            break
        else: 
            print("Invalid choice! Please try again! \n")

if __name__ == "__main__":
    main()
