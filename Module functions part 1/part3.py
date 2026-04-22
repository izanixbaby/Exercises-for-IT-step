# Write a function that prints an empty or solid square made out of some symbol. The function takes the following as parameters: 
# the length of the side of the square, a symbol, and a boolean variable:
# if it is True, the square is solid;
# if False, the square is empty.
def square_1(side,symbol,TF):
    if TF == "TRUE":
        print("  ▧ ", end=" ")

    if TF == "FALSE":
        print(" ▢ ", end=" ")
        
square_1(15,"&","TRUE")      
