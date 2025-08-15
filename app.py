#String Methods
course = "Python for beginners"
length = len(course)
print(length)
upper_case = course.upper()
print(upper_case)
lower_case = course.lower()
print(lower_case)
find_P = course.find('P')
print(find_P)
find_o = course.find('o')
print(find_o)
find_beginners = course.find('beginners')
print(find_beginners)
replace_characters = course.replace('beginners', 'Intermediate')
print(replace_characters)
is_Python_in_course = 'Python' in course
print(is_Python_in_course)
is_python_in_course = 'python' in course
print(is_python_in_course)