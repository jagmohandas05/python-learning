
numbers = (10, 20, 30, 20, 40, 20)

#count
print(numbers.count(20))

#index
print(numbers.index(20))

#length
print(len(numbers))

#for loop
print("\nFor Loop:")
for num in numbers:
    print(num)

#while loop
print("\nWhile Loop:")
i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1

#Use of 'in' keyword - whether an item is exist or not
print(20 in numbers)
print(80 in numbers)