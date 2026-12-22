# importing the random module for randomization processes
import random

# Importing "hangman_art" and "logo" for the Hangman Game from hangman_art.py
from hangman_art import stages, logo

# Importing "word_list" for the Hangman Game from hangman_words.py
from hangman_words import word_list

# Printing imported "logo" from hangman_art.py to improve UI of Game
print(logo)

#The number of lives the User Has to Complete the Hangman Challenge
lives = 6

# Randomly choosing a word from "Word_List" using random module
chosen_word = random.choice(word_list)

# Printing Chosen word for Reference & Testing Code Accuracy
print(chosen_word)

# MAIN - Creating a "placeholder" with the same number of blanks as the "chosen_word" from the "word_list" by Randomization
placeholder = ""
word_length = len(chosen_word)  # length of "chosen_word" needed for range() in line 16
for position in range(word_length):
    placeholder += "_"  # Adding a "_" for every letter in "chosen_word"
print(placeholder)  # Printing the "placeholder" as ______ according to No. of Letters in "chosen_word"

# Used to store letters correctly guessed by User in Hangman Game used in for loop in line 30
correct_letters = []  # Initialized outside while loop so the list Won't Be Wiped Blank Every Loop.

# MAIN - Using a while loop to let the user guess again until the Game is Over.
game_over = False
while not game_over:  # While the game is not finished

    # Showing the user how many lives he/she has left in the Game
    print(f"**************************{lives}/6 LIVES LEFT**************************")

    # The "guess" letter of User is stored as lowercase until "game_over" is True
    guess = input("Guess a letter: ").lower()

    #If the user has entered a letter they have already guessed, Do Not Reduce Lives and remind the User they already guessed it
    if guess in correct_letters:
        print(f"You have already guessed {guess}")

    # Creating a "display" that puts the guess letter in the right positions and "_" for Unfilled Guesses & Wrong Guesses
    display = ""  # Empty string to fill "_" in "Placeholder" if User Guess is Correct

    # Ex- Loops through Each Letter in "chosen_word" (aardvark) considering the "guess" (a) letter made by User which will add the "guess" letter to each place it appears in the "chosen_word"(aa___a__)
    for letter in chosen_word:  # "letter" is a temporary variable that holds the letter currently checked in "chosen_word" in line 68
        if letter == guess:
            display += letter  # Correct "guess" letter is added to the empty string "display" with String Concatenation
            correct_letters.append(
                guess)  # Append the correctly guessed letters to "correct_letters" empty list Outside while loop
            # ISSUE - After each "guess" in line 87 the "display" will reset Ex- 1st-->aa___a__ 2nd-->__r___r_

        # SOLUTION to issue in line 98 given below
        # If the current "letter" we are looping in line 93 is in the list of "correct_letters" appended for each Previous Loop in line 96 add it to display so it won't give output like in line 98 ISSUE Ex- 1st-->aa___a__ 2nd-->aar__ar_
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"  # Unfilled spaces and Wrong Guesses as "_"

    print(display)

    # If "guess" letter is not a letter in the "chosen_word". "lives" must be reduced by 1
    if guess not in chosen_word:
        lives -= 1
        # Improving User Experience by informing the guess is incorrect and that costed a life
        print(f"You guessed {guess}, that's not in the word. You Lose a Life.")
        # If lives go down to 0 then the Game Should Stop, and it should print "You Lose"
        if lives == 0:
            game_over = True #If all 6 lives are lost, the while loop must end ie Game Over
            print("**************************NO LIVES REMAINING, YOU LOSE!**************************")
            print(f"The Correct Word is {chosen_word}") #Showing the User the Correct Word if he/she loses

    # If the "_" is no longer present as a Placeholder in "display" after several attempts, the Game is Over ie the Word was Guessed Correctly
    if "_" not in display:
        game_over = True  # The while loop will stop if no "_" in display Else it will repeat the while loop as "not game over" in line 85 is True
        print("**************************CONGRATULATIONS, YOU WIN!**************************")

    # Print the ASCII art from "stages" that corresponds to the current number of "lives" the user Has Remaining
    print(stages[lives])
