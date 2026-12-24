
#PACKING: Storing multiple values into a single tuple is called tuple packing.
student = "Rahul", 25, "Python"
print(student)

#INFO: Notice that parentheses are optional when packing multiple values.

#UNPACKING: Extracting tuple values into separate variables is called tuple unpacking.
student = ("Rahul", 25, "Python")
name, age, course = student
print(name)
print(age)
print(course)

#Example:
employee = ("Mohan", "QA Engineer", 10)

name, designation, experience = employee

print("Name:", name)
print("Designation:", designation)
print("Experience:", experience, "years")