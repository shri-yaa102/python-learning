import random

# generate a random number between 1 and 10
secret_number = random.randint(1, 10)

#welcome message
print("Welcome to the number guessing game!")
print("I'm thinking of a number between 1 and 10")

#ask the user to guess
guess = int(input("Take a Guess:"))

#Check if the guess is correct
if guess == secret_number:
    print("wow! You guessed it right!")
    
else:
    print(f"oops! The correct number was {secret_number}. Better luck next time!")