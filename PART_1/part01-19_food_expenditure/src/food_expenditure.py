weekly_expenditure = 1.0
weekly_expenditure = float(input("How many times a week do you eat at the student cafeteria? "))
weekly_expenditure = weekly_expenditure * float(input("The price of a typical student lunch? "))
weekly_expenditure = weekly_expenditure + float(input("How much money do you spend on groceries in a week? "))
print(f"Average food expenditure:\nDaily: {weekly_expenditure / 7} euros\nWeekly: {weekly_expenditure} euros")