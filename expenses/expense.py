import datetime

now = datetime.datetime.now()

class Expense:
    def __init__(self,name,amount,description,category):
        self.__name = name
        self.__amount = amount
        self.__description = description
        self.__category = category
        self.__date_added = now.strftime("%d-%m-%Y, %H:%M:%S")
        
    def expense_info(self):
        print(f"Name:{self.__name}\nAmount: {self.__amount}\nCategory: {self.__category}\nDescription{self.__description}\nDate added: {self.__date_added}")

    def to_dict(self):
        return {
            "Name":self.__name,
            "Amount":self.__amount,
            "description":self.__description,
            "Category": self.__category,
            "Date added": self.__date_added
        }
