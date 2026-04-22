# you have a tupple containing canr manufacturers and then replace it with the new value 
 

data = ("suzuki", "suzuki", "aek")
newdata = list(data)

brand = input('typer the brand you replace')

replacement = input("the brand you want to replace with")

for i in range(len(newdata)): 
    if replacement[i] == data:
        replacement[i]= replacement
    
    data= tuple(newdata)
    
    print(data)