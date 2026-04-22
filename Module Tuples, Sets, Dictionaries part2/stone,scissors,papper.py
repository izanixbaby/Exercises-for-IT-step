# stone scissors, paper game . 



rock = "R"

papper = "P"

scissors = "S"



print("welccome to my rock,scissors,papper, game")

total_player1=0  
total_player2=0
while total_player1 <5 and total_player2<5:


    move1 =input("player1 please choose your move R rock , P for papper or S  for Scissors" ).upper()
    move2 =input("player2 please choose your move R rock , P for papper or S  for Scissors").upper()
    if move1 == move2:
      total_player2+=0 
      total_player1+=0
      
    if move1 == "R" and move2== "P":
 
        total_player2+=1
 
    elif move1 == "R" and move2 == "S":
        total_player1+=1

    elif  move1 == "P"  and move2 ==  "S":
        total_player2+=1
    elif  move1 == "P"  and move2 ==  "R":
        total_player1+=1

    elif  move1 == "S"  and move2 ==  "P" :
        total_player1+=1
    elif  move1 == "S"  and move2 ==  "R": 
        total_player2+=1


    if total_player1 == 5:

        print("player 1 is winner")
    
        break
    elif total_player2 == 5:

        print("player 2 is winner")

        break
     
      