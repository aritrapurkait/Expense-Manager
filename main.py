from expense_manager import ExpenseManager
import sys



Manager = ExpenseManager()
Manager.load_data()


while True :
    print("====================================")
    print("     Expense Manager                ")
    print("1.   Add Expense                    ")
    print('2.   View Expense                   ')
    print("3.   Delete Expense                 ")
    print("4.   Edit Expense                   ")
    print("5.   Find Expense                   ")
    print("6.   Filter Expense                 ")
    print("7.   Summary                        ")
    print("====================================")

    choice = int(input("Enter Your Choice: \n"))

    if choice == 1:
        Manager.add_expense()
        Manager.save_data()
    elif choice == 2:
        Manager.view_expense()
        Manager.save_data()
    elif choice == 3:
        Manager.delete_expense()
        Manager.save_data()
    elif choice == 4:
        Manager.edit_expense()
        Manager.save_data()
    elif choice == 5:
        Manager.search_expense()
    elif choice == 6 :
        Manager.filter_expense()
    elif choice == 7 :
        Manager.expense_summary()
    elif choice == 0:
        sys.exit()