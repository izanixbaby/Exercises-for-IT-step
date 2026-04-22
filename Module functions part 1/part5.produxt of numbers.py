# Write a function that returns the product of numbers in a specified range. 
# The start and end points of the range are passed as parameters.
# If the order of these points is incorrect (e.g., 5 is the end, and 25 is the start),
# swap them.

def product_range(x,y):
    product = 1
    if float(x)>float(y):
        x, y = y, x 
        product= 1
    for i in range(x,y):
    
        product*=i
    print(product)

product_range(10,2)
  

