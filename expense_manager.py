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
            print("No Expenses!")
        for expense in self.expenses:
            print("=====================================")
            print(expense)

    def expense_summary(self):
        total_expense = 0 
        total_spent = 0
        avg_expense = 0.00
        highest_expense = 0
        lowest_expense = float("inf")


        if not self.expenses:
            print("No Expenses !")
            return
        else:
            for expense in self.expenses:
                total_expense += 1
                total_spent += expense.amount
                highest_expense = max(highest_expense,expense.amount)
                lowest_expense = min(lowest_expense,expense.amount)

        avg_expense = float(total_spent) / total_expense

        print("EXPENSE SUMMARY".center(40, "="))
        print(f"Total Expenses: {total_expense}")
        print(f"Total Spent: ₹{total_spent}")
        print(f"Average Expense: ₹{avg_expense:.2f}")
        print(f"Highest Expense: ₹{highest_expense}")
        print(f"Lowest Expense: ₹{lowest_expense}")
        print("".center(40, "="))
        return
    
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
        option = int(input("Filter Based On? \n1.Category\n2.Payment Method\n3.Date\n4.Amount\nEnter Your Choice: "))

        if option == 1:
            category_identifier = input("Enter Your Category: ")
            found = False
            for expense in self.expenses:
                       if (category_identifier).lower() == (expense.category).lower():
                           print(expense)
                           found = True
            if not found :
                print("Category not Found")        
        elif option == 2:
            payment_identifier = input("Payment Identifier: ")
            for expense in self.expenses:
                if (payment_identifier).lower() == (expense.payment).lower():
                    print(expense)
        elif option == 3 :
            date_identifier = input("Enter Date in DD-MM-YY format: ")
            for expense in self.expenses:
                if date_identifier == expense.date:
                    print(expense)
        elif option == 4 :
            amount_option = int(input("1.Less Than or Equal\n2.Greater Than or Equal\nEnter your choice: "))
            amount = int(input("\nEnter Amount: "))
            if amount_option == 1:
                for expense in self.expenses:
                    if expense.amount <= amount:
                        print(expense)
            elif amount_option == 2:
                for expense in self.expenses:
                    if expense.amount >= amount:
                        print(expense)
            else :
                print("Invalid Choice! ")
        else:
            print("Invalid Choice! ")


    def save_data(self):
        db = []
        for expense in self.expenses:
            db.append(expense.to_dict())
        self.storage.save_database(db)

    def load_data(self):
        db = self.storage.load_database()
        for items in db:
            self.expenses.append(Expense.from_dict(items))


