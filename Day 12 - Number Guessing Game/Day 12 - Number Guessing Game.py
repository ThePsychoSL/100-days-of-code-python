# Importing randint from random module for randomization functions with integers
from random import randint
# Choosing a random integer from 1 to 100 for the User to guess
answer = randint(1, 100)

# Importing logo from art.py
from art import logo

# Printing the 'computer_guess' for testing purposes
# print(answer)

# Global Constant to display number of attempts for 'easy' and 'hard' level
EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

def check_answer(user_guess, actual_answer, turns):
    """Function to check users' guess against Actual Answer and Returns number of attempts remaining"""
    if user_guess > actual_answer:
        print("Too High.")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too Low.")
        return turns - 1
    else:
        print(f"You got it! The answer was {actual_answer}")

def set_difficulty():
    """Function to set difficulty of the Game"""
    level = input("Choose a Difficulty. Type 'easy' or 'hard': ").lower()
    if level == "easy":
        return EASY_LEVEL_TURNS
    elif level == "hard":
        return HARD_LEVEL_TURNS

def game():

    # Printing the logo imported from art.py
    print(logo)

    """Main Function with the Game Content"""
    print("Welcome to the Number Guessing Game! ")
    print("I'm thinking of a Number between 1 and 100. ")

    # Calling the function set_difficulty() and storing it in 'turns'
    turns = set_difficulty()

    guess = 0 # Initializing the 'guess' variable so the while loop condition below will work
    while guess  != answer:

        # Lets User know how many attempts he/she has according to game difficulty and current attempt
        print(f"You have {turns} attempts remaining to guess the Number")

        # Let the User guess a Number
        guess = int(input("Make a guess: "))

        # Calling the check_answer() function
        # The check_answer() function has only one return value which is 'turns' so the below calling of check_answer() function will return the no. of turns
        # Since it returns the current no. of turns, the entire function call is stored in 'turns' variable which is used in line 44 to output current attempt number
        turns = check_answer(guess, answer, turns)

        if turns == 0:
            print("You've run out of guesses. You lose!")
            # A function can be stopped using the return keyword as once a return occurs a function completely stops and does not execute a single line of code below the executed return statement
            # since the game should end when turns = 0, the return ideally stops the function ie the game by definition
            return
        elif guess != answer:
            print("Guess Again. ")

# Calling the game() function
game()

