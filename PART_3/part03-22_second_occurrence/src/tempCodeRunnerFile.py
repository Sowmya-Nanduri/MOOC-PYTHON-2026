word = input("Please type in a string: ")
substring = input("Please type in a substring: ")
index = word.find(substring)
word2 = word[index:]
index2 = word2.find(substring)
if index2 == -1:
    print("The substring does not occur twice in the string.")
else:
    print(f"The second occurrence of the substring is at index {index2}")