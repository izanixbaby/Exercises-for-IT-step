# user type a number if bigger than 0 print possitive if smaller than 0 print negative 


num = input("please enter your number to see if it's negative or positive..")
data =float(num)

if data>0:
        print(f"your {data} is positive")
elif data<0:
    print(f"your {data} is negative" )
elif data == 0:
        print(f"your {data} is zero" )
else:
    print("please type a float number")