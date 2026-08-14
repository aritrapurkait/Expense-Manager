from expense import Expense

class ExpenseManager:
    def __init__(self):
        self.expenses = []
    def add_expense(self):
        id = int(input("Enter id: \n"))
        amount = int(input("Enter The amount : \n"))
        category =input("Enter Category: \n") 
        date = input("Enter Date DD-MM-YY : \n")
        payment = input("Enter Payment Method: \n")

        x = Expense(id,amount,category,date,payment)
        self.expenses.append(x)
    def view_expense(self):
        n = len(self.expenses)
        for i in range(n):
            print("=====================================")
            print(self.expenses[i])
    def edit_expense():
        pass
    def delete_expense():
        pass
    def search_expense():
        pass
    def filter_expense():
        pass

