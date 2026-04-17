person1 = input("Person 1:\nName: ")
person1_age = int(input("Age: "))
person2 = input("Person 2:\nName: ")
person2_age = int(input("Age: "))
if person1_age > person2_age:
    print(f"The elder is {person1}")
elif person2_age > person1_age:
    print(f"The elder is {person2}")
else:
    print(f"{person1} and {person2} are the same age")