while True:
    string_input = input("Please type in a string: ")
    if string_input != "":
        print(string_input)
        print("-" * len(string_input))
    else:
        break