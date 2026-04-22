data =(1,22,333,444,22,555)

one_digit = 0 

two_digit = 0 

three_digit = 0 

for i in data: 
    if len(str(i))== 1:
        one_digit +=1
    elif len(str(i))== 2:
        two_digit += 1 
    elif len(str(i))== 3:
        three_digit +=1
        
print("two digit is:", two_digit) 
        