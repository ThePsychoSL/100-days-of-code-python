# Love Calculator Challenge
# Write a function called calculate_love_score() that tests the compatibility between two names.  To work out the love score between two people: 
# 1. Take both people's names and check for the number of times the letters in the word "TRUE" occurs.   
# 2. Then check for the number of times the letters in the word "LOVE" occurs.   
# 3. Then combine these numbers to make a 2 digit number and print it out. 

# e.g. name1 = "Angela Yu" name2 = "Jack Bauer"
# T occurs 0 times, R occurs 1 time, U occurs 2 times, E occurs 2 times 
# Total = 5 

# L occurs 1 time, O occurs 0 times, V occurs 0 times, E occurs 2 times 
#Total = 3 

# Love Score = 53 

boy = input("Enter Name of Boy: ")
girl = input("Enter Name of Girl: ")

def calculate_love_score(boy_name, girl_name):
    #Combining both names using String Concatenation to checkt the Count at Once
    combined_names = boy_name + girl_name 
    
    # Using the count method to return the number of times a specified letter appears in the string
    t = combined_names.count("t")
    r = combined_names.count("r")
    u = combined_names.count("u")
    e = combined_names.count("e")
    first_digit = t + r + u + e #Gets the Count as an Integer
    
    l = combined_names.count("l")
    o = combined_names.count("o")
    v = combined_names.count("v")
    e = combined_names.count("e")
    second_digit = l + o + v + e #Gets the Count as an Integer
    
    #Since the numbers must be Combined not Added, the "first_digit" and "second_digit" must be converte to String so they can be Concatenated
    score = str(first_digit) + str(second_digit)
    print(score)
    
calculate_love_score(boy_name=boy, girl_name=girl)
    
    
    