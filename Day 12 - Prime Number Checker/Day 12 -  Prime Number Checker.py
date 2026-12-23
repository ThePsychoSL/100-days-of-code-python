# Prime Number Checker
# Prime Numbers are numbers that can only be cleanly divided by themselves and 1
# N.B. - 2 is a prime number because its only divisible by 1 and itself
# N.B. - 1 is not a prime number because it is only divisible by 1

# Importing pyfiglet module to create ASCII art banner
import pyfiglet
# Creating an ASCII Art Banner called PRIME NUMBER CHECKER and storing it in 'banner'
banner = pyfiglet.figlet_format("PRIME NUMBER CHECKER", font="slant")


def is_prime():
    
    # Printing 'banner' created using pyfiglet module everytime the program starts
    print(banner)
    
    # Asks the user for a number input to check prime/non-prime status
    number_to_check = int(input("Enter number to check: "))
    """Function which checks wether a number is prime and non-prime and returns a statement"""
    # Number 2 is a special case prime number that cannot be identified from general logic (line 3)
    if number_to_check == 2:
        return f"{number_to_check} is a prime number"
    
    # Number 1 is a special case non-prime number that cannot be identified from general logic (line 4)
    if number_to_check == 1:
        return f"{number_to_check} is not a prime number"
    
    # 'divisor' as placeholder for each loop till 'num_to_check'
    # Rather than trying to check the definition of a prime number, the program check what contradicts the definition to distinguish between prime and non-prime numbers
    for divisor in range(2, number_to_check):
        # Checks if the 'number_to_check' is divisible by any other number till 'number_to_check' (exclusive)
        if number_to_check % divisor == 0:
            return f"{number_to_check} is not a prime number"
    # The reason an 'else' statement is not written with below code but rather indented with the for loop itself is because how return statements work in python
    # When a return gets called all the code below it becomes void automatically so if the if statement above (n % divisor == 0) true it will never scane for the next return statement below as the program exists once one return is called
    # In python, when there is a if statement with return, it is considered best practice to NOT WRITE else but write the next return without indentation as it will only be triggered if the previous return does not happen
    return f"{number_to_check} is a prime number"

while input("Would you like to check if Number is Prime/Non-Prime: Type 'y' or 'n': ") == "y":
    # printing the is_prime() function with its parameter set to 'number_to_check'
    print(is_prime())