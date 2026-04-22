# typring 2 numbers and see if they aree equal if no then print them in ascending order 

num= int(input("type a number"))
num2= int(input("type your second number"))
data =[]

if num == num2:
    print("your numbers are equal")

# elif num>num2:
#   print(f"Ascending order of your numbers is {num2} ,{num}")
  
# elif num<num2:
#   print(f"Ascending order of your numbers is {num} ,{num2}")

elif num>num2:
  data.append(num2)
  data.append(num)
elif num<num2:
  data.append(num)
  data.append(num2)
  
print(data)
  
  

  
  
  
  


