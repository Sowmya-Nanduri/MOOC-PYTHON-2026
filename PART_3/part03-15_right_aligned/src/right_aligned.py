sentance = input("Please type in a string: ")
if len(sentance) == 20:
    print(sentance)
elif len(sentance) < 20:
    print("*" * (20 - len(sentance)) + sentance)