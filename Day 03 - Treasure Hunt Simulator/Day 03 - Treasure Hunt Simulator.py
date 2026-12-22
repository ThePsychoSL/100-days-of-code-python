print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')

print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

cross_road = input("You're at a cross road, Where do you want to go?\n" 
                   "Type 'left' or 'right' ").lower()

if cross_road == "left":
    print("You see an island far away.")
    wait_or_swim = input("Type 'swim' to Swim to the Island or "
                         "'wait' to wait for a Boat? ").lower()
    if wait_or_swim == "wait":
        print("You arrived at the island safely!")
        print("There is a Big Mansion with 3 doors, "
              "one Red, one Blue and the other Yellow\n"
              "Please choose the door you prefer as per given instructions.")
        door_color_choose = input("R for Red, B for Blue and Y for Yellow: ").lower()
        if door_color_choose == "y" :
            print("Congratulations! You have found the Treasure")
        elif door_color_choose == "r" :
            print("You fell into a pit of fire and you Burned to Death. Game Over!")
        elif door_color_choose == "b" :
            print("You fell into a lake filled with Sharks and got Eaten Alive. Game Over!")
        else:
            print("Wrong Door, You die, Game Over!")

    else:
        print("You got Eaten by Sharks while Swimming, Game Over!")
elif cross_road== "right" :
    print("You get caught by Some Demons and You get Killed, Game Over!")
else:
    print("You went Another Way and got eaten by Some Meat-Eating Mutants")