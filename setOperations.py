
#NOTE: Set operations help us compare two sets and identify common, different and unique elements.

#NOTE: Union combines all unique elements from both sets.
#Operator: |,    Method: union()

a = {10, 20, 30, 40}
b = {30, 50, 40, 60}
print('Union:')
print(a | b)
print(a.union(b))


#NOTE: Intersection returns only the common elements present in both sets.
# Operator: & Method: intersection()
print('\nIntersection:')
print(a & b)
print(a.intersection(b))

#NOTE: Difference returns elements that exist in the first set but not in the second set.
#Operator: -  &  Method: difference()
print('\nDifference:')
print(a - b)
print(a.difference(b))
print(b.difference(a))

#NOTE: Symmetric Difference - Returns elements that exist in either set, but not in both
print('\nSymmetric Difference:')
print(a ^ b)

#NOTE: Checking Subsets and Supersets
A = {10, 20}
B = {30, 10, 40, 20}
print(A.issubset(B))
print(B.issuperset(A))

#NOTE: Checks whether two sets have no common elements.
A = {10, 20, 30}
B = {40, 50, 60}
print(A.isdisjoint(B))


#NOTE: Practical Example: Removing Duplicate Test Cases
print('\n\nPractical Example: ')
smoke_tests = ["TC001", "TC002", "TC003", "TC004", "TC002"]
regression_tests = ["TC003","TC004","TC005","TC006"]

print('Remove Duplicates:')
unique_smoke = set(smoke_tests)
print(unique_smoke)

print('\nFind common test cases:')
common_test = unique_smoke.intersection(regression_tests)
print(common_test)

print('\nFind test cases only in smoke:')
only_smoke = unique_smoke.difference(regression_tests)
print(only_smoke)
