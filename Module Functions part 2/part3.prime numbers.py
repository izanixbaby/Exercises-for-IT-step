# Write a function that determines how many prime numbers 
# there are in the list of integers. The list is passed as a parameter.
# The result is returned from the function.

def prime_counter(lst):
    count=0
    for i in lst:
        if i == 2:
            count+=1
        elif lst[i] > 2:
            for k in range(2,lst[i]):
                lst[i]%k != 0
                count+=1
    return count    
        
print(prime_counter([1,2,29,13,5,9]))
