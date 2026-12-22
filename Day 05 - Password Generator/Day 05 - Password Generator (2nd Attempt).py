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

password_list = []

for character in range(1, password_letters + 1):
    random_character = random.choice(letters)
    password_list.append(random.choice(letters))

for character in range(1, password_symbols + 1):
    random_character = random.choice(symbols)
    password_list.append(random.choice(symbols))

for character in range(1, password_numbers + 1):
    random_character = random.choice(numbers)
    password_list.append(random.choice(numbers))

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""
for character in password_list:
    password += character

print(f"Your password can be: {password}")