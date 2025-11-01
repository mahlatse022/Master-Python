# A list of fruits
fruits = ["apple", "banana", "cherry"]

# Loop through each fruit in the list and print it
for fruit in fruits:
    print(fruit)

# Loop through each letter in the string "Mahlatse" and print it
for letter in "Mahlatse":
    print(letter)

# Loop through numbers from 0 to 4 (range(5) gives 0, 1, 2, 3, 4)
for i in range(5):
    print(i)

# Loop through numbers from 1 to 9, skipping by 2 each time
# (range(1, 10, 2) gives 1, 3, 5, 7, 9)
for i in range(1, 10, 2):
    print(i)

# A dictionary storing personal information
person = {"name": "Mahlatse", "age": 27, "city": "Polokwane"}

# Loop through the dictionary and print each key-value pair
for key, value in person.items():
    print(f"{key}: {value}")
