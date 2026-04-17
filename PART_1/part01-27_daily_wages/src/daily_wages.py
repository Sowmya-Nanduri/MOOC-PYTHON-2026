hourly_wage = float(input("Hourly wage: "))
hours_worked = int(input("Hours worked: "))
day_of_the_week = input("Day of the week: ")
if day_of_the_week == "Monday" or day_of_the_week == "Tuesday" or day_of_the_week == "Wednesday" or day_of_the_week == "Thursday" or day_of_the_week == "Friday":
    print(f"Daily wages: {hourly_wage*hours_worked} euros")
elif day_of_the_week == "Sunday":
    print(f"Daily wages: {hourly_wage*hours_worked*2} euros")