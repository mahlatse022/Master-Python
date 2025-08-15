#Basic Data Type
name = "Mahlatse" #string
age = 28 #integer
height = 2.5 #float
is_male = True #boolean

#Collection (Container) Data Types
nums = [1, 2, 3] #list:	Ordered, mutable sequence
point = (1, 2) #tuple: Ordered, immutable sequence
colors = {"red", "blue", "yellow", "green", "red"} #set:	Unordered collection of unique elements
person = {"name": "Alice"} #dict:	Key-value pairs (dictionary)


print(colors)  # Output: {'red', 'blue, 'yellow', 'green'} — duplicate red is removed
colors.add("pink")
print(colors) # Output: {'red', ''blue, 'yellow', 'green', 'pink'}
colors.remove("red")  # Raises error if red not in set
colors.discard("green") # No error if green is missing
print(colors)  #Output: {'blue, 'yellow', 'pink'}
colors.update(["red", "green"])
print(colors)  #Output: {'blue, 'yellow', 'pink', 'red', 'green'}
colors.clear()
print(colors) #Output: set()