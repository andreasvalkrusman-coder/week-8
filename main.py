import random


number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

attempts = 3

while attempts > 0:
    guess = int(input("Guess a number between 1 and 10: "))
    
    attempts = attempts - 1

    if guess == number:
     print("Congratulations! You guessed the correct number.")
else:
    print("Sorry, thats wrong. Better luck next time!")

    print(f"You have {attempts} attempts left.")

if guess != number:
    print(f"Game over! The correct number was {number}.")









""" while guess != number:
    print("Wrong guess. Try again.")
    guess = int(input("Guess a number between 1 and 10: "))

if guess == number:
    print("Congratulations! You guessed the correct number.")
else:
    print("Sorry, thats wrong. Better luck next time!") """




