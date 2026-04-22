#Implement the first task through a function. The function should take a number as a parameter and return the factorial. The correctness check of the data obtained must be inside the function. Create two versions of the function implementation:
#The first version does not handle the exception inside the function. All handling is on the outside;
#The second version handles the exception inside the function.



def factorial(n):
    try: 
        if n < 0: 
            raise Exception
        result = 1
        for i in range(1 , n+1): 
            result *=i
        return result
    except Exception:
        return  "Error: Negative number"

num = int(input("enter a number"))
print(factorial(num))