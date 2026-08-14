from expense_manager import ExpenseManager
import sys



Manager = ExpenseManager()


while True :
    print("====================================")
    print("     Expense Manager                ")
    print("1.   Add Expense                    ")
    print('2.   View Expense                   ')
    print("====================================")

    choice = int(input("Enter Your Choice: \n"))

    if choice == 1:
        Manager.add_expense()
    elif choice == 2:
        Manager.view_expense()
    elif choice == 0:
        sys.exit()