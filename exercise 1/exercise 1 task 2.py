#task 2 

user_choice1 = int(input("Type your salary"))
choice2 = int(input("Type your monthly loan expense"))
choice3= int(input("Type your sum of utilities"))

left= user_choice1-choice2-choice3
print(f"Your expendable income after loan and utilities is:{left}")