count = 0
thesum = 0
mean = 0
positive_numbers = 0
negative_numbers = 0
print("Please type in integer numbers. Type in 0 to finish.\n... the program asks for numbers")
while True:
    number = input("Number: ")
    number = int(number)
    if number != 0:
        count += 1
        thesum += number
    if number > 0: positive_numbers += 1
    if number < 0: negative_numbers += 1
    if number == 0:
        break
mean = thesum / count
print(f"Numbers typed in {count}")
print(f"The sum of the numbers is {thesum}")
print(f"The mean of the numbers is {mean}")
print(f"Positive numbers {positive_numbers}")
print(f"Negative numbers {negative_numbers}")