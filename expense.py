class Expense:
    def __init__(self,expense_id,amount,category,date,payment_method):
        self.expense_id = expense_id
        self.amount = amount
        self.category = str(category)
        self.date = str(date) 
        self.payment = payment_method

    def __str__(self):
        return f" ID: {self.expense_id} \n Amount: {self.amount} \n Category: {self.category} \n Date: {self.date} \n Payment Method: {self.payment} "

    def to_dict(self):
        return {"ID": self.expense_id, "amount" : self.amount, "category":self.category,"date":self.date,"paymentmethod":self.payment }

    @classmethod
    def from_dict(cls,data):
         return cls(data["ID"],data["amount"],data["category"],data["date"],data["paymentmethod"])