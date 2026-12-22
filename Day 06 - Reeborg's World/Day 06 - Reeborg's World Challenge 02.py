#Link to Reeborgs World Challenge - https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%203&url=worlds%2Ftutorial_en%2Fhurdle3.json

#Function for Turning Right
def turn_right():
    turn_left()
    turn_left()
    turn_left()

#Function for Jumping a Hurdle
def hurdle_jump():
    turn_left()
    move() 
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
    
while not(at_goal()):
    if wall_in_front():
        hurdle_jump()
    else:
        move()
    

################################################################
# WARNING: Do not change this comment.
# Library Code is below.
################################################################
