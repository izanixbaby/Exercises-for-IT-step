# Write a function to 
# find the minimum in a list of integers. 
# The list is passed as a parameter. The result is returned from the function.

def list_min(lst):
    n=lst[0]
    for i in range(len(lst)):
        if lst[i]<n:
            n= lst[i]
    return n

print(list_min([6,5,1]))
