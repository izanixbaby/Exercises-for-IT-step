# Write a function that 
# takes two lists as a parameter 
# and returns a list containing the elements of both lists.

def concatinate_lists(lst1,list2):
    for i in lst1:
       list2.append(i)
    return list2

print(concatinate_lists([2,3,4],[5,6,7]))

            
    
