# Importing and Printing the Logo from art.py
import art
print(art.logo)

# Importing Instagram Account Data from game_data.py
from game_data import data

# Import random module for randomization functions
import random

def format_data(account):
    """Formats the account data in game_data.py and returns printable format for Options A & B"""
    # Calls the key 'name' to obtain relevant value from key:value pair from the random instagram account selected from 'data' list in game_data.py
    account_name = account["name"]
    # Calls the key 'description' to obtain relevant value from key:value pair from the random instagram selected from 'data' list in game_data.py
    account_description = account["description"]
    # Calls the key 'country' to obtain relevant value from key:value pair from the random instagram account selected from 'data' list in game_data.py
    account_country = account["country"]

    # Returns the called values of the keys 'name', 'description' and 'country' from 'data' list in game_data.py
    return f"{account_name}, a {account_description}, from {account_country}"

def check_answer(user_guess, follower_A, follower_B):
    """Take the users' guess and tell the follower counts and return if they go it right."""
    if follower_A > follower_B and user_guess == "a":
        return True
    elif follower_A > follower_B and user_guess == "b":
        return False
    elif follower_A < follower_B and user_guess == "b":
        return True
    elif follower_A < follower_B and user_guess == "a":
        return False
    else:
        return None

# Initializing 'score' to keep track of the score of the Users' correct guesses
score = 0

# Variable used to keep the while loop running until Game Ends
game_should_continue = True

# 'account_B' is randomly generated at first outside the while loop so it can be equated to 'account_A' for the first time as an initialization
# Afterward this won't be needed and a value for 'account_B' will be there within the while loop which will take the place of 'account_A'
account_B = random.choice(data)

while game_should_continue:
    # Generating two random instagram accounts' data from 'data' list in game_data.py using random module
    # Making account at position B become the next account at Position A
    account_A = account_B
    account_B = random.choice(data)

    # There is an extremely rare chance where both 'account_A' and 'account_B' becomes the same which must be addressed
    if account_A == account_B:
        account_B = random.choice(data) # Making sure they will always be two different personalities to compare 'follower_count'

    # 'account_A' takes a random 'data' in game_data.py and its formatted in format_data() function
    print(f"Compare A: {format_data(account = account_A)}")

    print(art.vs) # Printing the VS logo from art.py between A & B

    print(f"Against B: {format_data(account_B)}")

    # Asks the User to guess who has more followers in Instagram
    guess = input("Who has more followers? Type 'A' or 'B': ").lower()

    # Clear the screen so everything needed currently is only visible
    print("\n" * 30)
    # After clearing the screen off un-needed data, the logo of the game is reprinted to make it more interactive
    print(art.logo)

    # Get the follower count of each Instagram account for comparison
    follower_count_A = account_A["follower_count"]
    follower_count_B = account_B["follower_count"]

    # Comparing the follower counts to check if User guess is correct or wrong using check_answer() function
    is_correct = check_answer(user_guess = guess, follower_A = follower_count_A, follower_B = follower_count_B)
    if is_correct:
        score += 1 # Increases the score by 1 for each correct guess
        print(f"You're right! Current Score: {score}")
    else:
        print(f"Sorry, that's wrong. Final Score: {score}")
        game_should_continue = False # If answer is wrong, the while loop stops ie Game Over
