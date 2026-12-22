import random

#Characters that can be used for the Password
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

#Inputs for Password Generator
print("Welcome to the Python Password Generator!")
password_letters = int(input("How many letters would you like in your password? \n"))
password_symbols = int(input(f"How many symbols would you like? \n"))
password_numbers = int(input(f"How many numbers would you like? \n"))

#Randomly picking Characters according to How Many the User Asked from Each Type of Character
randomly_picked_letters = random.choices(letters, k=password_letters)
randomly_picked_symbols = random.choices(symbols, k=password_symbols)
randomly_picked_numbers = random.choices(numbers, k=password_numbers)
password_as_list_without_shuffle = randomly_picked_letters + randomly_picked_symbols + randomly_picked_numbers
print(password_as_list_without_shuffle)

#Convert the randomly picked letters from a list (by default) into a single string
picked_letters = "".join(randomly_picked_letters)
picked_symbols = "".join(randomly_picked_symbols)
picked_numbers = "".join(randomly_picked_numbers)

#Password in order of chosen Without Shuffle as a Single String
password_without_shuffle = f"{picked_letters}{picked_symbols}{picked_numbers}"

#Converting Password without Shuffle to a list to use random.shuffle()
password_as_list = list(password_without_shuffle)
random.shuffle(password_as_list)
print(password_as_list)

#Converting the shuffled list to a single string as before
final_password = "".join(password_as_list)

#printing final shuffled password
print(f"Your password can be {final_password}")