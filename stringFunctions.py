
name = "learn Python "

#functions
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.strip())
print(name.replace("P","C"))
print(name.find("y"))
print(name.count("n"))

#String Concatenation
first_name = "jagmohan"
last_name = "dash"
full_name = first_name + " " + last_name
print(full_name)

#String Length
length = len(full_name)
print("String Length :", length)

#String Formatting (f-strings)
myname = first_name.capitalize() 
age = 25
print(f"My name is {myname} and I am {age} years old")

