word = input("Please type in a string: ")
substring = input("Please type in a substring: ")
index1 = word.find(substring)
if index1 == -1:
    print("The substring does not occur twice in the string.")
else:
    index2 = word.find(substring, index1 + len(substring))
    if index2 == -1:
        print("The substring does not occur twice in the string.")
    else:
        print(f"The second occurrence of the substring is at index {index2}.")