number = int(input("Please type in a number: "))
i = 1
j = 2
while i <= number:
    if i < j <= number:
        print(j)
        j += 2
    print(i)
    i += 2