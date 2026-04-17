fahrenheit = int(input("Please type in a temperature (F): "))
print(f"{fahrenheit} degrees Fahrenheit equals {(fahrenheit-32)/1.8} degrees Celsius")
if (fahrenheit-32)/1.8 < 0:
    print("Brr! It's cold in here!")