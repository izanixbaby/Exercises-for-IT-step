# You have three tuples of integers. 

a= (1, 2, 3)

b = (4, 5, 6)

c = (7, 8, 9)


# Find elements that are present in each tuple 

# and at the same position in each tuple.

# Iterate over elements at the same position in each tuple
for x, y, z in  zip(a, b, c):
       print(x, y, z)