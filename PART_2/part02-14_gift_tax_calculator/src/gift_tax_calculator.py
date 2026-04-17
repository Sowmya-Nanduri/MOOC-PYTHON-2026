value = int(input("Value of gift: "))
if value < 5000:
    print("No tax!")
elif 5000 <= value < 25000:
    print("Amount of tax: " + str(100 + (value - 5000) * 0.08) + " euros")
elif 25000 <= value < 55000:
    print("Amount of tax: " + str(1700 + (value - 25000) * 0.10) + " euros"  )
elif 55000 <= value < 200000:
    print("Amount of tax: " + str(4700 + (value - 55000) * 0.12) + " euros")
elif 200000 <= value < 1000000:
    print("Amount of tax: " + str(22100 + (value - 200000) * 0.15) + " euros")
else:
    print("Amount of tax: " + str(142100 + (value - 1000000) * 0.17) + " euros")

