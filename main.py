from expenses.expense import Expense
from utils.file_tools import save_to_json,get_from_json


def add_expense():
    name = input("Enter name of the Item:   ").strip().capitalize()
    amount = float(input(f"Enter {name}'s amount:   "))
    description = input(f"Enter {name}'s description:  ").capitalize().strip()
    category = input(f"Enter {name}'s category: ").capitalize().strip()

    expense = Expense(name,amount,description,category)

    expense_data  = expense.to_dict()

    save_to_json(expense_data)
add_expense()

def view_expense():
    expenses = get_from_json()

    if expenses == []:
        print("No expenses found!")
    else:
        print(f"Name: {expenses['Name']}\nAmount: {expenses['Amount']}\nDescription: {expenses['description']}\nCategory: {expenses['Category']}\nDate added: {expenses['Date added']}")

    

view_expense()


 
    
    

