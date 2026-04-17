attempts = 0
pin = 4321
while True:
    user_input = int(input("PIN: "))
    if user_input != pin:
        print("Wrong")
        attempts += 1
    if user_input == pin:
        attempts += 1
        if attempts == 1:
            print(f"Correct! It only took you one single attempt!")
            break
        else:
            print(f"Correct! It took you {attempts} attempts")
            break
