#Print the multiplication table in the user-specified range. 
# If the user specified 3 and 5, the multiplication table might look like this:

n1=int(input("type a number"))
n2=int(input("type the second end of the range"))

for j in range (n1, n2+1):
 for i in range(1, 11):
    print(f"{j}*{i}={i*j}", end="\t")
 print()