
#A tuple is a collection of multiple items stored inside parentheses ()
# Python tuples have four important characteristics:
# 1. Ordered: Items maintain their insertion order.
# 2. Immutable: You cannot modify items after creating a tuple.
# 3. Allow duplicates: You can store repeated values.
# 4. Heterogeneous: You can store different data types together.
# Important: The biggest difference between a list and a tuple is that lists are mutable, 
# whereas tuples are immutable.

fruits = ("Apple", "Banana", "Cherry", "Dragon Fruits")
print(fruits)

#different data types
items = ("Python", 101, 13.5, True)
print(items)

#empty tuples
my_tuples = ()
print(my_tuples, type(my_tuples))

#Tuple with One Element
my_tp = (10,)
print(my_tp, type(my_tp))
#Why do we need a comma?
#Because Python considers parentheses as grouping symbols. Without the comma, 
#Python treats the value as an integer.

#indexing
print(fruits[0])
print(fruits[-2])

#slicing 
numbers = (10, 20, 30, 40, 50, 60)
print(numbers[0:3])
print(numbers[2:5])
print(numbers[:4])
print(numbers[2:])
