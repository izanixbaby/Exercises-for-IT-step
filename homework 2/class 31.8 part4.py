# display times o this fruit occurs as  element or as part of eleement ( like banana fruit)
userchoice = input("choice")
data = ["banana", "apple","apple","apple" "bananafuit"]

count = 0



for i in data:
    if userchoice in i:
        count += 1
print(count)

        # count += i.count(userchoice)
