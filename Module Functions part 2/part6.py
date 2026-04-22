# Write a function that calculates the power of each element from the list of integers. 
# A value for the power is passed as a parameter, 
# the list is also passed as a parameter. The function returns a new list containing the results.

def power_list(lst,power):
     lstpower=[]
     for i in lst:
         lstpower.append(i**power)
     return lstpower     
print(power_list([2,3,4],2))