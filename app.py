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

#Modifying a set using built-in functions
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

#Modifying a list using built-in functions
nums.append(4)
print(nums)  # [1, 2, 3, 4]
nums.extend([5, 6])
print(nums)  # [1, 2, 3, 4, 5, 6]
nums.insert(0, 0)  # insert 0 at index 0
print(nums)  # [0, 1, 2, 3, 4, 5, 6]
nums.remove(3)
print(nums)  # [0, 1, 2, 4, 5, 6]
last = nums.pop()     # removes 6
print(last)           # 6
print(nums)           # [0, 1, 2, 4, 5]
nums.reverse()
print(nums)  # [5, 4, 2, 1, 0]
nums.sort()
print(nums)  # [0, 1, 2, 4, 5]
nums.clear()
print(nums)  # []

