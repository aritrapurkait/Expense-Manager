from expense import Expense
import storage
from storage import Storage

class ExpenseManager:
    def __init__(self):
        self.expenses = []
        self.storage = Storage()

    def add_expense(self):
        id = int(input("Enter id: \n"))
        amount = int(input("Enter The amount : \n"))
        category =input("Enter Category: \n") 
        date = input("Enter Date DD-MM-YY : \n")
        payment = input("Enter Payment Method: \n")

        x = Expense(id,amount,category,date,payment)
        self.expenses.append(x)

    def view_expense(self):
        if not self.expenses:
            print("No Expesnse!")
        for expense in self.expenses:
            print("=====================================")
            print(expense)
    
    def edit_expense(self):
        IsFound = False
        paymentidentifier = int(input("Enter ID of the Transcation You want to Edit: \n"))
        for expense in self.expenses:
            if expense.expense_id == paymentidentifier:
                IsFound = True
                print("Which Option Do You Want To Edit? \n 1.Amount \n 2.Category \n 3.Date \n 4.Payment Method ")
                choice = int(input("Enter Your Choice: \n"))
                if choice == 1:
                    expense.amount = (int(input("Enter New Ammount: \n")))
                    print("Amount Successfully Edited")
                elif choice == 2:
                    expense.category = input("Enter new Category: \n")
                    print("Category Updated")
                elif choice == 3:
                    expense.date = input("Enter new Date: \n")
                    print("Date Updated Successfully")
                elif choice == 4 :
                    expense.payment = input("Enter new Payment Method: \n")
                    print("Payment Method Updated")
                else:
                    print("Invalid Choice")
        if IsFound == False :
             print("Invalid ID")

    
    def delete_expense(self):
        paymentidentifier = int(input("Enter ID for The Payment: \n"))
        for expense in self.expenses:
            if expense.expense_id == paymentidentifier :
                self.expenses.remove(expense)

    def search_expense(self):
        isFound = False
        paymentidentifier = int(input("Enter ID for The Payment: \n"))       
        for expense in self.expenses:
            if expense.expense_id == paymentidentifier:
                isFound = True
                print(expense)
        if isFound == False:
            print("ID not Found")
        
    def filter_expense(self):
        category_identifier = input("Enter Your Category: ")
        for expense in self.expenses:
            if category_identifier == expense.category:
                print(expense)

    def save_data(self):
        db = []
        for expense in self.expenses:
            db.append(expense.to_dict())
        self.storage.save_database(db)

    def load_data(self):
        db = self.storage.load_database()
        for items in db:
            self.expenses.append(Expense.from_dict(items))


