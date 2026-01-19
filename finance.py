# finance.py
import pandas as pd

class FinanceManager:

    def __init__(self):
        self.crops = pd.read_csv("data/crops.csv")
        self.expenses = pd.read_csv("data/expenses.csv")
        self.seasons = pd.read_csv("data/season.csv")

    def calculate_crop_costs(self):
        self.load_data()
        for crop in self.crops["crop_name"].unique():
            total_expense = self.expenses[
                self.expenses["crop_name"] == crop
                ]["price"].sum()

            self.crops.loc[
                self.crops["crop_name"] == crop, "cost"
            ] = total_expense

            # اجمع كل الإنتاج لكل محصول وليس أول قيمة فقط
            total_production = self.crops.loc[
                self.crops["crop_name"] == crop, "production"
            ].sum()

            self.crops.loc[
                self.crops["crop_name"] == crop, "profit"
            ] = total_production - total_expense

        self.crops.to_csv("data/crops.csv", index=False)
    def calculate_seasons(self):
        self.load_data()
        for _, season in self.seasons.iterrows():
            season_date = str(season["date"])

            season_crops = self.crops[
                self.crops["season_date"].astype(str) == season_date
                ]

            total_cost = season_crops["cost"].sum()
            total_production = season_crops["production"].sum()
            profit = total_production - total_cost

            self.seasons.loc[
                self.seasons["date"] == season["date"],
                ["total_cost", "total_production", "profit"]
            ] = [total_cost, total_production, profit]

        self.seasons.to_csv("data/season.csv", index=False)


    def load_data(self):
            self.crops = pd.read_csv("data/crops.csv")
            self.expenses = pd.read_csv("data/expenses.csv")
            self.seasons = pd.read_csv("data/season.csv")