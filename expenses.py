# expenses.py
from base import BaseManager

class ExpenseManager(BaseManager):

    def __init__(self):
        super().__init__("data/expenses.csv")

    def add(self):
        expense_type = input("ادخل نوع المصروف: ")
        price = float(input("ادخل سعر المصروف: "))
        crop_name = input("ادخل اسم المحصول المرتبط: ")

        new_row = {
            "type": expense_type,
            "price": price,
            "crop_name": crop_name
        }

        self._df.loc[len(self._df)] = new_row
        self._save_data()

        print("تمت إضافة المصروف بنجاح")