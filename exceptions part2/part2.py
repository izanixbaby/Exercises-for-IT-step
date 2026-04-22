#Implement the first task through a function. The function should take a number as a parameter and return the factorial. The correctness check of the data obtained must be inside the function. Create two versions of the function implementation:
#The first version does not handle the exception inside the function. All handling is on the outside;
#The second version handles the exception inside the function.

  
def factorial(n):
    if n<0: 
        raise Exception("Negative Number:")
    for i in range(1, 1+n ):
        result *=i 
    return result


try: 
     num = int(input("enter a number:"))
     print("Factorial:", factorial(num))
except Exception:
    print("Error: Please enter a non-negative number.")