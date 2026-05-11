word = input("Word: ")
print("*" * 30)
total_spaces = 30 - len(word) - 2
left_spaces = total_spaces // 2
right_spaces = total_spaces - left_spaces
print("*" + " " * left_spaces + word + " " * right_spaces + "*")
print("*" * 30)