from flask import Flask, render_template, request, redirect
from typing import List, Dict
import json
import os

# data.json
class Expense:
    def __init__(self, amount:float, category:str, description:str, date:str):
        self.amount = amount 
        self.category = category
        self.description = description 
        self.date = date

    def to_dict(self) -> Dict:       
        return {"amount": self.amount, "category": self.category, "description":self.description, "date":self.date}

class ExpenseTracker:
    def __init__(self, file_name="data.json"):
        self.file_name = file_name
        self.expenses = []
        if os.path.exists(self.file_name):
            with open(self.file_name,"r") as f:
                try:
                    data = json.load(f)
                    self.expenses = [Expense(d["amount"], d["category"], d["description"], d["date"]) for d in data]
                except: self.expenses = []

    def save(self):
        with open(self.file_name,"w") as f:
            json.dump([e.to_dict() for e in self.expenses], f, indent=4)

# --- THE WEB PART ---
app = Flask(__name__)
tracker = ExpenseTracker()

@app.route('/')
def home():
    total = sum(e.amount for e in tracker.expenses)
    return render_template('index.html', expenses=tracker.expenses, total=total)

@app.route('/add', methods=['POST'])
def add():
    # Geting data from the form
    new_ex = Expense(
        amount=float(request.form['amount']),
        category=request.form['category'],
        description=request.form['description'],
        date=request.form['date']
    )
    tracker.expenses.append(new_ex)
    tracker.save()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    if 0 <= id < len(tracker.expenses):
        tracker.expenses.pop(id)
        tracker.save()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
