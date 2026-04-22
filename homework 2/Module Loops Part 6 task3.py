# Task 3
# Count the number of integers in the range from 100 to 9999 that have different digits.

count=0

for i in range (100, 1000):
    a = i // 100        # 1 (hundreds place)
    b = (i // 10) % 10  # 2 (tens place)
    c = i % 10          # 3 (ones place)
    if a != b and a !=c and  b!=c :
        count+=1
print(count)