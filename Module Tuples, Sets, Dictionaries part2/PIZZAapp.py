


def PIZZAPP():
    
    inputa = input("please let u know the size of pizza that you want by type: S,M OR L, pleasetype capita letter").upper()
      
    if inputa == "S":

        price = 10
    
    elif inputa == "M":

        price =  12

    elif inputa == "L":

        price = 15
    
    inputisheese = input("let us know how much if you want extra cheese with yuping yes or no")

    if inputisheese == "yes":

        cheeseprice = 2

    else:

        cheeseprice = 0

    Bill = (( price + cheeseprice) * 1.12)*1.15

    print(f"your bill for your {inputa} pizza is {Bill}")
    
PIZZAPP()
