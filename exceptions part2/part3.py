#Write a program that allows a user to fill a list from the keyboard with numbers. After receiving the data, display a menu that allows you to perform the following operations:
#Displaying the list;
#Obtaining the maximum value in a list;
#Obtaining the minimum value in a list;
#Displaying the value of an element by an index entered by a user;
#Deleting an element by an index entered by a user.
#Handle an exception that occurs when an element is out of a list (a user entered an invalid value for an element index in a list) and print an error message.


numds = []
# fill list

n= int(input("How many numbers"))
for i in range(n):
    nums.append(input("enter number:"))
    
while True:
    print("\nMenu")
    print("1 - Show list")
    print("2 - Max value")
    print("3 - Min value")
    print("4 - Show element by index")
    print("5 - Delete element by index")
    print("0 - Exit")
    
    choice = input("Choose: ")
    if choice == "1":
        print(nums)

    elif choice == "2":
        print("Max:", max(nums))

    elif choice == "3":
        print("Min:", min(nums))

    elif choice == "4":
        try: 
            i = int(input("Index:"))
            print(num[i])
        except Exception:
            print("Error , invalid index")
    elf if    try:
            i = int(input("Index: "))
            nums.pop(i)
            print("Deleted")
        except IndexError:
            print("Error: invalid index")

    elif choice == "0":
        break  