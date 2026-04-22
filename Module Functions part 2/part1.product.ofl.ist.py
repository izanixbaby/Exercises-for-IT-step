# Write a function that calculates the product of the elements from a list of integers. 
# The list is passed as a parameter. The result is returned from the function.

def product_list(lst):
    
    
    product=1
    for i in range(len(lst)):
        
        product*=lst[i]
    return product
print(product_list([1,2,3]))
