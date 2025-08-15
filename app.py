from datetime import datetime

name = input("What is your name? ")
birth_year = input("What is your birth year? ")
current_year = datetime.now().year
age = current_year - int(birth_year)
age = str(age)

print('Your name is ' + name + ', you are ' + age + ' years old.' )