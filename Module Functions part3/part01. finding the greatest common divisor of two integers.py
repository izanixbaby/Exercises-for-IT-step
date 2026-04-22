# Write a recursive function for 
# finding the greatest common divisor 
# of two integers.



def g_divisor(x, y):
    if y > x:
        x, y = y, x

    while True:
        z = int(x / y) #Το z είναι το πηλίκο της διαίρεσης, δηλαδή πόσες φορές χωράει το y μέσα στο x.
        rest = x - z * y

        if rest == 0:
            print(f"your greatest common divisor {y}")
            break
        else:
            x, y = y, rest   # continue with next step, # (1000, 75) → (75, 25), edw to palia y ginete x kai to upoloipo ginete y (1000, 75) → (75, 25), wste na borei na pame sto epomeno bima kai na kanei kick in to while loop kai na ginei i epomeni diaresi wste na doume an einai to kainourio upoloipo einai 0 an einai einai o greatest divisor an den einia xanaginete to whie loop 
            


g_divisor(1000,75)

 
 

        