from seasons import SeasonManager
from crops import CropManager
from expenses import ExpenseManager
from finance import FinanceManager

season_manager = SeasonManager()
crop_manager = CropManager()
expense_manager = ExpenseManager()

print("\n--- المواسم ---")
season_manager.show_data()
if input("هل تريد إضافة موسم؟ (y/n): ").lower() == "y":
    season_manager.add()

print("\n--- المحاصيل ---")
crop_manager.show_data()
print("1- إضافة محصول")
print("2- إضافة إنتاج لمحصول موجود")
choice = input("اختر: ")
if choice == "1":
    crop_manager.add()
elif choice == "2":
    crop_manager.add_production()

print("\n--- المصروفات ---")
expense_manager.show_data()
if input("هل تريد إضافة مصروف؟ (y/n): ").lower() == "y":
    expense_manager.add()

finance = FinanceManager()
finance.calculate_crop_costs()
finance.calculate_seasons()

print("\n--- الحسابات النهائية ---")
season_manager.show_data()