# The user types in two numbers (start and end points of the range).

# Analyze all the numbers in this range as follows: if the number is a multiple of 7, print it.


num1= int(input("type a number"))
num2= int(input("type your second number"))

for i  in range(num1,num2+1):
 if i % 7 == 0:
    print(i) 


