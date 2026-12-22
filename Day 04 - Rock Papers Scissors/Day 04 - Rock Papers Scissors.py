import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

#User Choice
print("Welcome to Rock, Paper, Scissors")
user_choice = int(input("What do you choose?\n Type 0 for Rock, 1 for Paper, 2 for Scissors: "))

if user_choice == 0:
    print(rock)
elif user_choice == 1:
    print(paper)
elif user_choice == 2:
    print(scissors)
else:
    print("Invalid Choice, You Lose!")

#Computer Choice
list_of_choices = [rock, paper, scissors]
computer_choice = random.choice(list_of_choices)
print(computer_choice)

#User chooses Rock
if user_choice == 0 and computer_choice == list_of_choices[0]:
    print("Its a Tie")
elif user_choice == 0 and computer_choice == list_of_choices[1]:
    print("You Lost")
elif user_choice == 0 and computer_choice == list_of_choices[2]:
    print("You Won")

#User chooses Paper
elif user_choice == 1 and computer_choice == list_of_choices[0]:
    print("You Won")
elif user_choice == 1 and computer_choice == list_of_choices[1]:
    print("Its a Tie")
elif user_choice == 1 and computer_choice == list_of_choices[2]:
    print("You Lost")

#User chooses Scissor
elif user_choice == 2 and computer_choice == list_of_choices[0]:
    print("You Lost")
elif user_choice == 2 and computer_choice == list_of_choices[1]:
    print("You Won")
elif user_choice == 2 and computer_choice == list_of_choices[2]:
    print("Its a Tie")

