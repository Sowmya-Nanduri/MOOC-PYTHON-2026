name = input("Please type in a string: ")
while len(name) > 0:
    print(name[-1])
    name = name[:-1]