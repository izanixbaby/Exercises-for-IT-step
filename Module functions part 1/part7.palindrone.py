# Write a function that checks if 
# a number is a palindrome. 
# The number is passed as a parameter. 
# If the number is a palindrome, 
# return true, otherwise false.



# ef palindron():
#     x = input("type the letter to see if its a palindrome")
#     if x == x[::-1]:
#         print("its a palindrome")
#     else:
#         print("its not a palindrome")

# func_name()  

def palindron():
    x= input("type the num to see if its a palindrome")
    if x == x[::-1]:
        return True
    else:
        return False

print(palindron())