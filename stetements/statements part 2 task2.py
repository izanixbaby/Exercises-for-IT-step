# the user types a number from 1 to 12 and we need to desplay the month of the year 

list = ["January", "February", "March", "April", "May", "June","July", "August", "September", "October", "November", "December"]

num = int(input("please type a number of the month so the month can be displayed"))

if 1<= num <=12: 
 print(f"the month is {list[num - 1]} ")
 
else:
    print("please use a number from 1-12")