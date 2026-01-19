# crops.py
from base import BaseManager

class CropManager(BaseManager):

    def __init__(self):
        super().__init__("data/crops.csv")

    def add(self):
        crop_name = input("ادخل اسم المحصول: ")
        season_date = input("ادخل تاريخ الموسم: ")

        production = float(input("ادخل كمية الانتاج: "))
        cost = float(input("ادخل تكلفة المحصول: "))

        profit = production - cost

        new_row = {
            "crop_name": crop_name,
            "season_date": season_date,
            "production": production,
            "cost": cost,
            "profit": profit
        }

        self._df.loc[len(self._df)] = new_row
        self._save_data()

        print("تمت إضافة المحصول بنجاح")

    def add_production(self):
        crop_name = input("ادخل اسم المحصول: ")
        additional = float(input("ادخل الكمية المضافة: "))

        if crop_name in self._df["crop_name"].values:
            index = self._df[self._df["crop_name"] == crop_name].index[0]
            self._df.at[index, "production"] += additional

            cost = self._df.at[index, "cost"]
            production = self._df.at[index, "production"]
            self._df.at[index, "profit"] = production - cost

            self._save_data()
            print("تم تحديث الانتاج بنجاح")
        else:
            print("المحصول غير موجود")