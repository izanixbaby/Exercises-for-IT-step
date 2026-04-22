#set 
# always in culry braces {}
# it does not allow you repeat the same date multiple times 
# it does not allow to put inside mutable type like list 
# of data but it allows immudable type of data like tuple
# python understands binary so if there is 0,1 and true , false in a set then it will read one one of this not both of them 
# in set the print will it in order , if it was list wouldnt do this
# max min functions are working 
# remove and discard both are removing an element. 
# remove if the odject that we want to remove does not exist will give error 
# with discart it will not give such error 
# frozen set

# if you ask two different setns to print(a & b ) then it will print the common values

# union function concatinates, merges 
# on frozen set does not allow to remove and add somehting to set

data= {1,2,3}
new_data= {5,6,7}
# new_data= frozenset(data)
# new_data.add(6)

# print(data)
# print(new_data)

- Addition ,add wouldnt work with set but data.union(new_data) union would work 

