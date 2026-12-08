import random

secret_number = random.randint(1, 10)

guess = int(input("guess a number between 1 to 10:"))

if guess == secret_number:
    print("You are correct")
else:
    print("Wrong answer")    
    print("The answer was: ", secret_number)