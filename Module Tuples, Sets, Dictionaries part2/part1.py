# Create an app that stores information about great basketball players. 

# Store the player's full name and height. 

# Provide the possibility to add, delete, search, 
# and replace data. Use a dictionary to store information.

nba_players = {
    "LeBron James": 206,
    "Stephen Curry": 188,
    "Kevin Durant": 211,
    "Giannis Antetokounmpo": 213,
    "Nikola Jokic": 211
}
inputa = str(input("tell me what action you want to take: add, delete, search,replace"))

# if input=="search":
#  print("type the pleayer that you want to search")

if inputa == "add":
 inputname = input("type the pleayer name")
 inputheight = input("type the pleayer height")
 nba_players[inputname] = inputheight

 print("your player has added with his height")
 
 print(nba_players)
 
if inputa == "search":
   inputname = input("type the pleayer name")
   for i, value in nba_players.items(): 
    if i == inputname:
        print(f"your seach result is,{i} :{value}  ")
    
if inputa == "delete":
    deletename = str(input("type the pleayer name you want to delete"))
    if deletename in nba_players:
        nba_players.pop(deletename)
        print(f"{deletename} has been removed.")
    else:
        print(f"{deletename} not found in the list.")
if inputa == "replace":
    replacedname = str(input("type the pleayer name you want to replace"))
    replacename = str(input("type the pleayer name you want to replace in format name surname"))
    height= input("type his height")                    
    if replacedname in nba_players:
        nba_players.pop(replacedname)
        nba_players[replacename] = height
    else:
        print(f"{replacedname} not found in the list.")    

print(nba_players)


 
 
 
