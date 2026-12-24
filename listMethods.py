
fruits = ["apple", "banana"]

#append
print(fruits.append("mango"))
print(fruits)

#insert
print(fruits.insert(1, "orange"))
print(fruits)

#extend (Add multiple items)
fruits.extend(["Guava", "Papita"])
print(fruits)

#Remove
fruits.remove("banana")
print(fruits)

#Pop (remove by index)
fruits.pop(2)
print(fruits)

#Sorts
fruits.sort()
print(fruits)

#Reverse
fruits.reverse()
print(fruits)

#Index
print(fruits.index('Guava'))

#Count
print(fruits.count('apple'))

#Copy
fruits1 = fruits.copy()
print(fruits1)

#Clear
print(fruits1.clear())
