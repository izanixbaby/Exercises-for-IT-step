# Question:- 

# fibbonacci squence
# write a function that takes a number and
# fibbonacci sequence is 0,1,1,2,3,5,8,
# it addition of last 2 element is new element
def func_name(parameter):
    lst=[0,1]
    while lst[-1] !=parameter:
        lst.append(lst[-1]+lst[-2])
    if lst[-1]==parameter:
        
        return lst
print(func_name(34))
    

    # returns  fibbonacci sequence 
    # create a list lst =[] 
    # and add 0,1 as a initial 
    # then grab last element by -1
    # and second last element by -2
    # adds them and append to list
    # rotate this sequence parameter  times
    # return the list
 

