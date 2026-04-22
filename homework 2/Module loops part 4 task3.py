# The user types in two numbers (start and end points of the range). Analyze all the numbers in this range. The output should be according to the rules specified below.

# If the number is a multiple of 3 (divisible by 3 without remainder), print the word Fizz. 
# 
# If it is a multiple of 5, print Buzz. If it is a multiple of 3 and 5, print Fizz Buzz. 
# 
# If the number is not a multiple of 3 or 5, print the number itself.

num1= int(input("type a number"))
num2= int(input("type your second number"))

for i  in range(num1,num2+1):
  if i % 3 ==0 :
     print("Fizz")
     


for i  in range(num1,num2+1):
  if i % 5 ==0 :
     print("Buzz")
     
for i  in range(num1,num2+1):
  if i % 5 ==0 and i % 3 ==0:
      print("Fizz Buzz")
      
     
    