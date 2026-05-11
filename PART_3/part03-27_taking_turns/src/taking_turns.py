end_number = int(input("Please type in a number: "))
if end_number == 1:
    print(end_number)
else:
    start_number = 1
    while start_number <= end_number:
        print(start_number)
        start_number += 1
        print(end_number)
        end_number -= 1
        if start_number == end_number:
            print(start_number)
            break