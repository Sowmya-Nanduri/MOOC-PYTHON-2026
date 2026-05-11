sentence = input("Please type in a sentence: ")
print(sentence[0])
i = 1
while i < len(sentence):
    if sentence[i-1] == " ":
        print(sentence[i])
    i += 1