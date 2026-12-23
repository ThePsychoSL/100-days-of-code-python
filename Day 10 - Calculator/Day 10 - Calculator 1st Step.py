# Importing and Printing the logo from art.py
from art import logo
print(logo)

def add(n1, n2):
    """adding two numbers"""
    return n1 + n2

def subtract(n1, n2):
    """subtracting two numbers"""
    return n1 - n2

def multiply(n1, n2):
    """multiplying two numbers"""
    return n1 * n2

def divide(n1, n2):
    """dividing two numbers"""
    return n1 / n2

# mathematical operations where key is operation symbol and value is the LITERAL function (add/subtract/multiply/divide) in key:value pair
operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}

# Variable used to loop through the calculator program if user needs
should_accumulate = True

# Picking the first number for calculation
num1 = float(input("What's the first number? ")) #num1 is written outside while loop so it will not override if statement in line 48

while should_accumulate:

    # Picking the operation required to be done between the two numbers
    operation_symbol = input("+\n-\n*\n/\nPick an Operation: ")

    # Picking the second number for calculation
    num2 = float(input("What's the next number? "))

    # Goes into the 'operations' dictionary and finds the key which coincides with 'operation_symbol' and performs the function which relates to the 'operation_symbol'
    answer = operations[operation_symbol](num1,num2)
    print(f"{num1} {operation_symbol} {num2} = {answer}")

    # Asks user if they would like to continue calculations with the previous answer
    choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ")

    if choice == "y":
        num1 = answer
    else: # User choosing "n" which means a new calculation without previous answer
        should_accumulate = False # Since this entire while loop was made for if 'choice' = 'y' ie working with previous calculation, it is broken in else statement
        print("\n" * 20) # Creates 20 line breaks which gives the illusion of a new screen to the user (In reality if the user scrolls 20 rows upwards, the previous calculations can be found)
        

# ISSUE - In the else statement in line 52, after 'should_accumulate' equated to False the entire program stops, but when 'n' is input it must start a new calculation
# To start a new calculation the same while loop along with 'should_accumulate' and 'num1' must be repeated and modifying the code for it will drastically alter the structure of the code
# SOLUTION - This can be achieved by wrapping up all above in a main function called calculate() and calling it at the end of the else statement
# Since the above modification will drastically alter the code flow it will be done in Day 10 - Calculator 2nd Step


