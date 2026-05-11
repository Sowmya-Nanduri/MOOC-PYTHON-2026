string1 = input("Please type in a string: ")
start_index = 0
end_index = 2
print(string1[start_index])
while True:
    print(string1[start_index:end_index])
    end_index += 1
    if end_index > len(string1):
        break