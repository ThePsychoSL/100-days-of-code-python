#Link to Challenge - https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%201&url=worlds%2Ftutorial_en%2Fhurdle1.json

#Function for Turning Right
def turn_right():
    turn_left()
    turn_left()
    turn_left()

#Function for Jumping a Hurdle
def hurdle_jump():
    move()
    turn_left()
    move() 
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
    
for x in range(0,6):
    hurdle_jump()

################################################################
# WARNING: Do not change this comment.
# Library Code is below.
################################################################
