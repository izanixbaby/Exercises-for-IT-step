# ntupple name of car manufacturerss up to n times and replace them 

data = ("suzuki","suzuki","suzuki","mercedes")
brand= input("type the brand you want ot replace.")
replacement = input("type the replacement word")
newdata=[]

for i in data:
    if brand == i: 
       newdata.append(replacement)
    else: 
        newdata.append(i)

data = tuple(newdata)

print(data)
