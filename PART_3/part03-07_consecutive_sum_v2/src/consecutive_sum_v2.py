limit = int(input("Limit: "))
sum = 0
number = 1

list_strings = ""

while sum < limit:
    sum += number

    if number == 1:
        list_strings += str(number)
    else:
        list_strings += " + " + str(number)

    number += 1

print(f"The consecutive sum: {list_strings} = {sum}")