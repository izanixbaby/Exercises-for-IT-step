# Task 4

# The user types in an integer value. Remove all 3s and 6s from this integer and print it. 

num = input("Type a number : ")
numbers = [d for d in num]
result = []



    
# numbers.append(num)

for i in numbers:
    if i !="3" and i!="6":
     result.append(i)
     
pure_results=''.join(result)    
print(pure_results)
    