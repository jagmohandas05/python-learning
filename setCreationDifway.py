
number = {10, 20, 30, 40, 50}
print(number)

#empty set
my_set = set()
print(my_set, type(my_set))
# Why do we use set() instead of {}?
# Because empty curly braces {} create an empty dictionary, not a set.

#Creating a Set Using a List
list_number = [10, 20, 30, 20, 40, 10, 50, 30]
set_number = set(list_number)
print(set_number)
