# Write a function that returns the smallest of five numbers. Numbers are passed as parameters.

def min_of_5(x,y,z,n,e):

  data=[x,y,z,n,e]
  k= data[0]
  for i in  range(len(data)):
      if data[i]< k:
        k = data(i)

  print(k)       

min_of_5(5,6,7,8,9)  
