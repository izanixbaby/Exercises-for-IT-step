# The user types in two numbers (start and end points of the range). Analyze all the numbers in this range. Print the following:

# All numbers in the range;
# All numbers in the range in descending order;
# All numbers that are multiples of 7;
# How many numbers are multiples of 5.

num1= int(input("type a number"))
num2= int(input("type your second number"))
# All numbers in the range;
for i  in range(num1,num2+1):
    print(i)
# All numbers in the range in descending order;
for i in range(num2 , num1-1, -1):
 print(i)
 
 # All numbers that are multiples of 7;

for i  in range(num1,num2+1):
  if i % 7 ==0 :
     print(i)
 
 # How many numbers are multiples of 5.
for i  in range(num1,num2+1):
 if i % 5 ==0 :
  print(i)
 
 