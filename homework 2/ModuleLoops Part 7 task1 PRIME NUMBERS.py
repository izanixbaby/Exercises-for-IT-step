# Print all prime numbers in the user-specified range. 

# A number is prime if it is divisible only by itself and by one. For instance, 3 is a prime number, but 4 is not.
# if lst[i] == 2:
#             count+=1
#         elif lst[i] > 2:
#             for k in range(2,lst[i]):
#                 lst[i]%k != 0
num1= int(input("type a number"))
num2= int(input("type your second number"))
lst=[]
for i in range (num1, num2+1):
     if i > 1:  # primes are greater than 1
        for j in range(2, int(i ** 0.5) + 1):  # check divisibility
            if i % j == 0:
                break  # not a prime
        else:
            lst.append(i)  # executed only if no break occurs

print("Prime numbers:", lst)
            
     