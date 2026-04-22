# Write a function that removes a given number 
# from the list of integers. Return the number of 
# removed elements from the function.

def remove_function(lst):
    for i in lst:
        if i==5:
            lst.remove(i)
    return lst
print(remove_function([2,5,6]))
