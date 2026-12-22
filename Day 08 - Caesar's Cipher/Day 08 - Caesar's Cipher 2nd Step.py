#Importing logo for Caesars Cipher from the art.py file
from art import logo
print(logo) #Printing the Logo Imported

#The letters in the Alphabet used in Order to be Used for Encoding/Decoding Process
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# Variable to put the program inside a while loop so it can be restarted by the User if Needed
should_continue = True

#Using a While Loop to restart the program if needed by User
while should_continue:
    # Asking the User if he/she wants to Encode/Decode a Message
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()

    # Message typed by User to Encode/Decode
    text = input("Type your message:\n").lower()

    # The Amount of Shift which performs the Encryption/Decryption
    shift = int(input("Type the shift number:\n"))

    #Asking the User if he/she wants to restart the program
    restart = input("Type 'yes' if you want to go again. Otherwise, type 'no'. \n").lower()
    if restart == "no":
        should_continue = False
        print("Goodbye")

# Creating a function called caesar() combining the encrypt() and decrypt() functions mentioned in Step 1
def caesar(original_text, shift_amount, encode_or_decode):

    # Empty String to Encode/Decode the "original_text" inside the for loop
    cipher_text = ""  # Placed outside for loop below so it would not reset and accumulate all the Shifted Letters overtime in line 21

    for letter in original_text:  # Looping through each letter in "original_text"

        if letter not in alphabet: # If the 'original_text' contains numbers/symbols and other characters
            cipher_text += letter # Making sure no modifications happen to non-string characters
        else:
            # Checking if 'direction' is 'decode' so the 'shift_amount' will be backwards ie 'shift_amount' is negative/subtracted
            if encode_or_decode == "decode":
                shift_amount *= -1 # Making 'shift_amount' negative if 'decode' so it can be subtracted to get backward 'shift_amount'

            # Uses index() method which returns the zero-based position of the first occurrence of a specified value ("letter") in the list "alphabet"
            shifted_position = alphabet.index(letter) + shift_amount  # Adds/Subtracts the index and the shift amount to Identify the "shifted_position"

            # SOLUTION for ISSUE GIVEN in Step 01 in line 28 [Check explanations in Step 01 of Project]
            shifted_position %= len(alphabet)

            # Encoded/Decoded version of the "original_text" forming inside the for loop by shifting each "letter" in line 21 by "shift_amount"
            cipher_text += alphabet[shifted_position]

    # Printing the "cipher_text" ie Encoded "original_text"
    print(f"Here is the {encode_or_decode}d result: {cipher_text}")


caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)

# ISSUE - The code in line 56 must also be inside the While Loop as the function caesar() is the entire program and it being called is what makes the entire project.
# Why not just change it now without moving to a new file? Because a big change is done in the code by taking the inputs (direction, shift, text) below the caesar() function completely messing the codes flow
# Having this as the 2nd step makes it clearer about how the code looked like before the drastic change of placing the inputs below the caesar() function
# ISSUE resolved in Day 08 - Caesar's Cipher 3rd Step