# Importing the random module
import random

# Importing to print logo of BlackJack from art.py inside function play_game()
from art import logo

def deal_card():
    """Returns a Random Card from the Deck"""
    # The deck of cards used in the BlackJack Game
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    # Randomly a choosing a card from 'cards' list
    card = random.choice(cards)
    # Returning the randomly chosen 'card' from 'cards' so it can be resued unlike a print()
    return card


def calculate_score(cards):
    """Checks if the hand drawn is a BlackJack and returns 0"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    """Checks for the ace (11) and converts it to 1 if the score goes above 21"""
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)  # Removes the 11 ie Ace from the 'cards' list
        cards.append(1)  # Appends the 1 ie Ace from the 'cards' list

    """Getting the total of the values of the randomly selected cards and returns it"""
    return sum(cards)

def compare(u_score, c_score):
    """Comparing User and Computer Scores to identify the winner and loser"""
    # 'u_score' and 'c_score' instead of 'user_score' and 'computer_score' as these names are used in the global scope and might conflict with the function parameters
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "Lose, opponent has BlackJack"
    elif u_score == 0:
        return "Win, you got a BlackJack"
    elif u_score > 21:
        return "You went over. You Lose"
    elif c_score > 21:
        return "Opponent went over. You Win"
    elif u_score > c_score:
        return "You Win"
    else:
        return "You Lose"

# The entire BlackJack Game wrapped inside a function so it can be called repeatedly if the User wants to play repeatedly using a while loop as in line
def play_game():
    # Printing logo from art.py which will be printed everytime the game is restarted
    print(logo)
    # Empty List to store the randomly selected cards for the User from the Deck using Random Module
    user_cards = []
    # Empty List to store the randomly selected cards for the Computer from the Deck using Random Module
    computer_cards = []

    # Initializes 'computer_score' to a number not in the 'cards' list so the while loop below won't have issue of being undefined as 'computer_score' being inside the while loop above (local scope)
    # Cannot initialize to 0 as 0 is considered BlackJack in this game so -1 is used for Initializations
    computer_score = -1
    # Initialized just like 'computer_score' just in case of undefined issues
    user_score = -1

    # Variable to control the while loop and end the BlackJack game
    is_game_over = False

    # for loop to select the initial two cards for User and Computer
    for _ in range(2):
        # randomly selected card from 'cards' in deal_cards() stored in 'new_card_user' and 'new_card_computer'
        new_card_user = deal_card()
        new_card_computer = deal_card()

        # randomly selected 'new_card' is appended to the empty list 'user_cards'
        user_cards.append(new_card_user)
        # randomly selected 'new_card' is appended to the empty list 'computer_cards'
        computer_cards.append(new_card_computer)

    # while loop FOR USER to draw cards
    while not is_game_over:
        # Storing the sum of the values of 'user_cards' in 'user_score' which was returned by function 'calculate_score'
        user_score = calculate_score(user_cards)
        # Storing the sum of the values of the 'computer_cards' in 'computer_score' which was returned by function 'calculate_score'
        computer_score = calculate_score(computer_cards)

        # Printing both the randomly selected cards from 'cards' list for User along with the sum of the values of those randomly selected cards
        print(f"Your cards: {user_cards}, current score: {user_score}")
        # Printing only the first card of the 'computer_cards' as Computer is the dealer
        print(f"Computer's first card: {computer_cards[0]}")

        # If the User or Computer scores a BlackJack or User score exceeds 21, the game is Over
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            # Asking user if he/she needs another card or pass
            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ").lower()

            if user_should_deal == "y": # User request another card
                # Randomly selects a card by running the 'deal_card()' function and appends it to 'user_cards' list
                user_cards.append(deal_card())
            else:
                # Stops the while loop ie the BlackJack Game
                is_game_over = True

    # while loop FOR COMPUTER to also keep drawing cards as long as it's not a BlackJack (0) and Computer score being less than 17
    while computer_score != 0 and computer_score < 17:
        # Appending new cards until the while condition above remains True using 'deal_card()' function
        computer_cards.append(deal_card())
        # After appending more cards, the sum of values of all the cards are calculated
        computer_score = calculate_score(computer_cards)

    # Printing the final user and computer hands before calling compare() function to display the winner
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

    # Calling the compare function to check if User wins/loses and Printing the results
    print(compare(user_score, computer_score))

# Asks if the User wants to play a game of BlackJack
while input("Do you want to play a game of BlackJack? Type 'y' or 'n': ").lower() == "y":
    # 30 line breaks to create the illusion of a new screen by moving 30 rows down
    print("\n" * 20)
    #Calling the entire BlackJack Game wrapped in play_game() function
    play_game()
