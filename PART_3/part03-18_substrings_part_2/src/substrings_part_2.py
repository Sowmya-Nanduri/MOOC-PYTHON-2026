string1 = input("Please type in a string: ")
start_index = len(string1) - 1
end_index = start_index + 1
#print(string1[start_index])
while True:
    print(string1[start_index:end_index])
    start_index -= 1
    if start_index < 0:
        break