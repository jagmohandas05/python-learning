
#ADDING 
#add
fruits = {"Apple", "Banana"}
fruits.add("Cherry")
print(fruits)

#add existing elements 
fruits.add("Banana")
print(fruits)

#adding multiple elements to a set
#for this we need use UPDATE() method - but we need to pass list or tuples 
fruits1 = {"Apple", "Banana"}
fruits1.update(["Dragon", "Mango", "Orange"])
print(fruits1)

num = {10, 20}
num.update((40, 50, 60))
print(num)


#REMOVING
#Removes a specific element; raises KeyError if missing
fruits1.remove("Mango")
print(fruits1)

#Removes a specific element; no error if missing
fruits1.discard("Cherry")
print(fruits1)

#Removes and returns an arbitrary element
removed_item = fruits1.pop()
print('Removed item -', removed_item)
print(fruits1)

#Clear the set
fruits1.clear()
print(fruits1)

