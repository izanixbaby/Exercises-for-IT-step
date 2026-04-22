# You have three tuples of integers. Find elements unique for each list.

a= (1, 2, 3)

b = (4, 5, 6)

c = (7, 8, 9)

for n in a: 
    if a.count(n) == 1:
        print(n)    
for k in b:
    if b.count(k) == 1:
        print(k)

for l in c:
 if c.count(l)==1: 
     print(l)      