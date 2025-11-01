name = input("What is your name? ")
height = input(f"Thank you {name}, so how tall are you? ")
unit = input("Is your height in centimeter (cm) or meter (m)? ")

if unit.lower() == "m" or unit.lower() == "meter":
    height = int(height) * 100
    print(f"Your height in centimeter is {height}cm")
elif unit.lower() == "cm" or unit.lower() == "centimeter":
    height = int(height) / 100
    print(f"Your height in meter is {height}m")

