word = input("Please type in a word: ")
letter = input("Please type in a character: ")
while True:
    index = word.find(letter)
    index2 = index + 3
    result = str(word[index:index2])
    if len(result) == 3:
        print(result)
    else:
        break
    index += 1
    word = word[index:]