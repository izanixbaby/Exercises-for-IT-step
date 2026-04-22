
# Create an app Company. 
# Store the following information about a person:
#     full name, phone number, corporate email, job title, room number, skype. 
#     Provide the possibility to add, delete, search, and replace data. 
#     Use a dictionary to store information.



Dictionary = {
    "Izan": {
        "tel": "555555",
        "address": "England",
        "email": "izan@example.com"
    },
    "Anna": {
        "tel": "666666",
        "address": "Sweden",
        "email": "anna@example.com"
    },
    "Selim": {
        "tel": "777777",
        "address": "Poland",
        "email": "selim@example.com"
    }
    }
    
inputa = (input("Welcome to Company App, Tell me what action you want to take: add, delete, search,replace"))

if inputa == "search":
   inputname = input("type the  name")
   for i, value in Dictionary.items(): 
    if i == inputname:
        print(f"your seach result is,{i} :{value}  ")

if inputa == "delete":
    deletename = str(input("type the  name you want to delete"))
    if deletename in Dictionary:
        Dictionary.pop(deletename)
        print(f"{deletename} has been removed.")
    else:
        print(f"{deletename} not found in the list.")  
if inputa == "add":
 inputname = input("type the name")
 x = input("type the tel")
 addresss = input("type the adress")
 emailk = input("type the email")

 Dictionary[inputname] = {"tel":x, "address":addresss, "email":emailk}

print(Dictionary)

if inputa == "replace":

    inputname = input("type the name you want to make edits")
    
if inputname in Dictionary:
    change = input("type the thing you want to change, exactly tel, address or email")


    if change == "tel":
        newtel= input("type the telephone you want to change")
        [Dictionary][inputname]:newtel
else:
    print("name do not ecist in the company contact HR")
         