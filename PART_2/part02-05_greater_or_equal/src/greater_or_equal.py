integer1 = int(input("Please type in the first number:  "))
integer2 = int(input("Please type in another number: "))

if integer1 > integer2:
    print(f"The greater number was: {integer1}")
elif integer2 > integer1:
    print(f"The greater number was: {integer2}")
else:
    print("The numbers are equal!")