
from base import BaseManager

class SeasonManager(BaseManager):

    def __init__(self):
        super().__init__("data/season.csv")

    def add(self):
        season_id = int(input("ادخل رقم الموسم: "))
        date = input("ادخل تاريخ الموسم: ").strip()

        new_row = {
            "season_id": season_id,
            "date": date,
            "total_cost": 0,
            "total_production": 0,
            "profit": 0
        }

        self._df.loc[len(self._df)] = new_row
        self._save_data()
        print("تمت إضافة الموسم بنجاح")