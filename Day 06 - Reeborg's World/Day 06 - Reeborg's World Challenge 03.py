Link to Reeborgs Challenge - https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%204&url=worlds%2Ftutorial_en%2Fhurdle4.json

#Function for Turning Right
def turn_right():
    turn_left()
    turn_left()
    turn_left()

#Function for Jumping a Hurdle
def hurdle_jump():
    turn_right()
    move()
    turn_right()
    while front_is_clear():
        move()
    
while not(at_goal()):
    #Checking if right side is clear
    if right_is_clear():
        hurdle_jump()
    #Checking if there is a wall in front
    elif wall_in_front():
        turn_left()
    #Checking if there is a wall on right and front is clear
    elif wall_on_right() and front_is_clear():
        move()
        
        
    
        
        
    

################################################################
# WARNING: Do not change this comment.
# Library Code is below.
################################################################
