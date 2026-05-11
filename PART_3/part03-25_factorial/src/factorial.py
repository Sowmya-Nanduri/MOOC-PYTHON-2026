while True:
    number = int(input("Please type in a number: "))
    if number <= 0:
        print("Thanks and bye!")
        break
    product = 1
    i = 1
    while i <=number:
        product *= i
        i += 1
    print(f"The factorial of the number {number} is {product}")