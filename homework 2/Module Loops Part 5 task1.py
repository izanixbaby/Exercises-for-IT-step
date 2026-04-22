# Task 1
# The user types in two numbers. 
# Find the sum of all even, odd numbers and multiples of 9 in the specified range, as well as arithmetic mean of each group.

num1= int(input("type a number"))
num2= int(input("type your second number"))

totalodd = 0 

for i in range(num1, num2 + 1):
    if i % 2 == 1: #oddsum
        totalodd +=i
print("Odd sum =", totalodd)

totaleven = 0 
for i in range(num1, num2 + 1) :
    if i % 2 == 0:    #evensum =

      totaleven += i 


print("Even sum =", totaleven)
   

total9=0
for i in range(num1, num2 + 1) :
   if i % 9 == 0:  # multiple of 9 

     total9 +=i
print("multiples of 9s sum =", total9)
counter = 0 
total = 0 
for i in range(num1, num2 + 1):
    counter += 1
    total += i 
    
    mean = total/counter
    
print("mean is ", mean)


    