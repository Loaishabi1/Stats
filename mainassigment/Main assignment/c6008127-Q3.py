# Question 3
# A guessing game. The computer picks a whole number from 1 to 100 and the
# player has 5 guesses to find it. After each wrong guess the player is told
# whether the guess was too high or too low.

import random


def getGuess(guessNumber):

    """Ask for a guess until the player types
      a whole number from 1 to 100."""
    
    while True:
        answer = input("Guess " + str(guessNumber) + " of 5: ")
        try:
            guess = int(answer)

        except ValueError:
            print("Please type a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number from 1 to 100.")
            continue

        return guess


def playGame():

    """Play one game and say if the player won or lost."""

    secretNumber = random.randint(1, 100)
    maxGuesses = 5

    print("I am thinking of a number from 1 to 100. You have 5 guesses.")

    for guessNumber in range(1, maxGuesses + 1):
        guess = getGuess(guessNumber)

        if guess == secretNumber:
            print("Correct! You won in", guessNumber, "guesses.")
            return

        if guess < secretNumber:
            print("Too low.")
        else:
            print("Too high.")

    print("You lost. The number was", secretNumber)


playGame()
