
fruits = ("Apple", "Banana", "Cherry", "Dragon Fruits")
print(fruits)

#immutable
# fruits[1] = "Orange"
# print(fruits)

#if you want changes in tuples - what you need to do
#A: You can convert the tuple into a list, make the changes, and convert it back.

temp_list = list(fruits)
print(temp_list)

temp_list[1] = "Orange"

fruits = tuple(temp_list)
print(fruits)
