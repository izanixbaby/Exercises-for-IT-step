data = ("apple", "banana", "mango", "banana", "apricot", "lemon","lemon","lemon")

#create a dictionaty 
#histogram


mydictionty = {}
    
for i in data:
    if i in mydictionty:
        mydictionty[i]+=1
    else:
        mydictionty[i]=1
        
print(mydictionty)

# it reads if there is something in the disctionay and if there is not it adds it 
# if it excists it add +1 to its value 
    