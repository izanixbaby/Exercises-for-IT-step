# Write a function that takes two numbers as a parameter and displays all even numbers in between.

def even_indicator(x,y):
    data=[]
    for i in range(x,y+1):
        if i % 2 == 0:
            data.append(i)
    print(data)
        
even_indicator(2,10)      
