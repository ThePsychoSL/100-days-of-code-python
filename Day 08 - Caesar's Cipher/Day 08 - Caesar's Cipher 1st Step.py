#The letters in the Alphabet used in Order to be Used for Encoding/Decoding Process
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# Asking the User if he/she wants to Encode/Decode a Message
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()

# Message typed by User to Encode/Decode
text = input("Type your message:\n").lower()

# The Amount of Shift which performs the Encryption/Decryption
shift = int(input("Type the shift number:\n"))


#Creating a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.
def encrypt(original_text, shift_amount):
    # Empty String to Encode the "original_text" inside the for loop
    cipher_text = "" # Placed outside for loop below so it would not reset and accumulate all the Shifted Letters overtime in line 21

    for letter in original_text: #Looping through each letter in "original_text"
        # Uses index() method which returns the zero-based position of the first occurrence of a specified value ("letter") in the list "alphabet"
        shifted_position = alphabet.index(letter) + shift_amount #Adds the index and the shift amount to Identify the "shifted_position"

        # ISSUE - What happens if you try to shift z forwards by 9? Index Not In Range Error as z is last index (25)
        # SOLUTION - Uses the % operator to separate the remainder which can be considered the index
        # Ex - index of z (25) + shift amount (9) = 34 (out of range) --> 34 % 25 = 9 ie ISSUE solved
        shifted_position %= len(alphabet)

        # Encoded/Decoded version of the "original_text forming inside the for loop by shifting each "letter" in line 21 by "shift_amount"
        cipher_text += alphabet[shifted_position]

    # Printing the "cipher_text" ie Encoded "original_text"
    print(f"Here is the encoded result: {cipher_text}")

# Creating a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.
def decrypt(original_text, shift_amount):
    # Empty String to Decode the "original_text" inside the for loop
    cipher_text = "" # Placed outside for loop below so it would not reset and accumulate all the Shifted Letters overtime in line

    for letter in original_text: #Looping through each letter in "original_text"
        # Uses index() method which returns the zero-based position of the first occurrence of a specified value ("letter") in the list "alphabet"
        shifted_position = alphabet.index(letter) - shift_amount #Subtracts the index and the shift amount to Identify the "shifted_position"

        # ISSUE - What happens if you try to shift 'a' backwards by 9? NO ISSUE as negative indices start from last item in list
        shifted_position %= len(alphabet)

        # Encoded/Decoded version of the "original_text forming inside the for loop by shifting each "letter" in line 21 by "shift_amount"
        cipher_text += alphabet[shifted_position]

    # Printing the "cipher_text" ie Decoded "original_text"
    print(f"Here is the encoded result: {cipher_text}")

decrypt(original_text=text, shift_amount=shift)
encrypt(original_text=text, shift_amount=shift)

# OPTIMIZATION NEEDED - A single function can be written for encrypt & decrypt as the code is repetitive with minor changes (+/- in shift_amount). This was the first step of the project.
# In the Next Step (Day 08 - Caesar's Cipher 2nd Step), encrypt() and decrypt() functions will not be available but a new function which performs both functionalities is present named caesar() with all other progress to complete the project

# To be Continued in Day 08 - Caesar's Cipher 2nd Step as a New Project with OPTIMIZATION
