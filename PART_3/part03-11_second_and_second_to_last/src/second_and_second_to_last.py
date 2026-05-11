name = input("Please type in a string: ")
if name[1] == name[-2]:
    print(f"The second and the second to last characters are {name[1]}")
else:
    print("The second and the second to last characters are different")