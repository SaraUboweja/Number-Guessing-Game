import random
n= random.randint(1,10)
while True:
    x=int(input("Guess a number from 1-10: "))
    if x == n:
        print("Correct")
        break
    else:
        print("Incorrect, try again")