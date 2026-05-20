from typing import List,Dict              
import json
import os

# data.json
# TEMPLATE
class Expense:
    def __init__(self, amount:float, category:str, description:str, date:str)->None:
        self.amount = amount 
        self.category = category
        self.description = description 
        self.date = date
# OBJECT INTO DICTIONARY
    def to_dict(self) -> Dict:       
        return{
            "amount": self.amount,
            "category": self.category,
            "description":self.description,
            "date":self.date
        }
# DICTIONARY TO OBJECT
    @staticmethod
    def from_dict(data: Dict)->"Expense":
        return Expense(
            amount = data["amount"],
            category = data["category"],
            description = data["description"],
            date = data["date"]
        )


# LOGIC
class ExpenseTracker:
    def __init__(self,file_name:str = "data.json")->None:
        self.file_name = file_name
        self.expenses: List[Expense] = []
        self.load_expenses()

# READING DATA FROM JSON FILE
    def load_expenses(self)->None:
        if os.path.exists(self.file_name):
            with open(self.file_name,"r")as  file:
                try:
                    data = json.load(file)
                    self.expenses = [Expense.from_dict(item) for item in data]
                except json.JSONDecodeError:
                    self.expenses = []
# SAVING
    def save_expenses(self)->None:
        with open(self.file_name,"w")as file:
            json.dump([exp.to_dict() for exp in self.expenses],file,indent=4)
# ADDING
    def add_expenses(self,expense:Expense)->None:
        self.expenses.append(expense)
        self.save_expenses()
# VIEW
    def view_expenses(self)->None:
        if not self.expenses:
            print("No expenses found!")
            return
        print("\n Your Expenses are:\n ")
        print(f"{'ID':<3} | {'AMOUNT':<8} | {'CATEGORY':<20} | {'DESCRIPTION':<30} | {'DATE'} ")
        print("-----------------------------------------------------------------------------")
        for i,exp in enumerate(self.expenses,start=1):
            print(f"{i:<3} | {exp.amount:<8} | {exp.category:<20} | {exp.description:<30} |  {exp.date}")
            print("----------------------------------------------------------------------------")
# DELETE
    def delete_expenses(self,index:int)->None:
        if 0 <= index < len (self.expenses):
            del self.expenses[index]
            self.save_expenses()
            print("DELETED SUCCESSFULLY!")
        else:
            print("INVALID INDEX!!")

# 
def main()-> None:
    tracker = ExpenseTracker()
    
    while True:
            print(" === Expense Tracker ===")
            print("1.Add expenses")
            print("2.View expenses")
            print("3.Delete expenses")
            print("4.Exit")

            choice = input("Enter Choice:")

            if choice == "1":
                try:
                    amount = float(input("Enter amount: "))
                    category = input("Enter category:")
                    description = input("Enter description:")
                    date = input("Enter date (YYYY-MM-DD)")
                    
                    expense = Expense(amount,category,description,date)
                    tracker.add_expenses(expense)
                    print("Expenses added successfully!")

                except ValueError:
                    print("Invalid input! Amount must be a number")

            elif choice == "2":
                tracker.view_expenses()

            elif choice == "3":
                tracker.view_expenses()
                try:
                    index =  int(input("Enter index to delete:"))-1
                    tracker.delete_expenses(index)
                except ValueError:
                    print("Invalid input!")

            elif choice == "4":
                print("Good Bye!")
                break
            else: 
                print("Invalid choice! Please try again!")

if __name__ == "__main__":
    main()