# # The user types in a number form from 1 to 7 that represents a day of the week.
# v=int(input(f"please write which day of the week you select as a number from 1-7 "))
# if v == 1:
#     print("Monday")
# elif v == 2:
#     print("Teusday")  
# elif v == 3:
#     print("Wednesday")
# elif v == 4:
#     print("Thursday")
# elif v == 5:
#     print("Friday")
# elif v == 6:
#     print("Saturday")
# elif v == 7:
#     print("Sunday")
# else :
#     print("Please type a valid number")

list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

num = int(input("Enter a number (1-7) for the day of the week: "))

if 1 <= num <= 7:
    day = list[num - 1]  # subtract 1 because Python lists start at index 0
    print(f"The day is {day}.")
else:
    print("Invalid number! Please enter 1-7.")