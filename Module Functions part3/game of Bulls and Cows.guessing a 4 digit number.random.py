# Develop a game of Bulls and Cows. The program chooses a four-digit number, 
# and the player has to guess it. After the user enters a number, the program reports 
# how many digits of the number are guessed (bulls), 
# and how many digits are guessed and stand in the right place (cows). After guessing the number, 

# print the number of user's attempts. Use recursion in your game.
#
import random

computer_choice= str(random.randint(1000,9999))
attempt =0

human_choice=input("write a four digit number")
while computer_choice != human_choice:
    attempt+=1
    correct_digits=0
    correct_positions=0
    for i in range(len(computer_choice)):
        if human_choice[i] == computer_choice[i]:
                correct_positions+=1
        if human_choice[i] in computer_choice:
            correct_digits+=1
    print("Correct digits:", correct_digits, "Correct positions:", correct_positions)
    human_choice = input("Try again: ")
print("You guessed it in", attempt, "attempts! The number was:", computer_choice)


import random

computer_choise = str(random.randit(1000,9999))
attempt = 0 

human_choice=input("write a four digit number")

while computer_choice != human_choice:
    attempt+=1
    correct_digits=0
    correct_positions=0
    for i in range(len(computer_choice)):
        if human_choice[i]== computer_choice[i]
            correct positions+=1
        if human choice[i] in computer_choice:
            correct_digits+=1
    print("Correct digits:", correct_digits, "Correct positions:", correct_positions)
    human_choice = input("Try again: ")
    
print("You guessed it in", attempt, "attempts! The number was:", computer_choice)

            