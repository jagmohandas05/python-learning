
#List = A list is a collection of multiple items stored inside square brackets [ ].

#Characteristics of Lists
# Python lists have four important characteristics:
# 1. Ordered: Items maintain their position.
# 2. Mutable: You can modify items after creating a list.
# 3. Allow duplicates: You can store repeated values.
# 4. Heterogeneous: You can store different data types together.

fruits = ["Apple", "Banana", "Guava", "Orange"]
print(fruits)


#Different Data Types
my_list = ["Python", 15, 20.25, True]
print(my_list)

#List Indexing
print(fruits[0])
print(fruits[2])

print(fruits[-1])
print(fruits[-3])

#List Slicing
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[0:3])
print(numbers[2:5])
print(numbers[:4])
print(numbers[3:])

#Modifying List Elements
fruits[1] = "Mango"
print(fruits)