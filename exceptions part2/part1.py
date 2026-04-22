#Write a program that asks a user for a number and calculates its factorial.
# Handle an exception that occurs when a negative number is entered, and print an error message.

try: 
    num = int(input("enter a number:"))
    
    if num < 0: 
        raise Exception("Negative Number")
    
    factorial = 1 
    for i in range(1,num +1 ):
        factorial *= i 
    
    print("Factorial:", factorial)
    
except Exception:
      print("Error: Please enter a non-negative number.")
        
    
              
              