# Importing logo from art.py and printing it
from art import logo
print(logo)


continue_bidding = True # Variable to keep the while loop running as long as there are more bidders
# Empty Dictionary to add the 'bidder_name' and 'bid_price' as key:value pairs
bid_info = {} # Placed outside while loop so the inputs stored 'bidder_name' and 'bid_price'

while continue_bidding:
    bidder_name = input("What is your name? ") # Name of the Bidder
    bid_price = int(input("What is your bid? $")) # The Amount Bidded by the Bidder

    bid_info[bidder_name] = bid_price # Adding each 'bidder_name' and 'bid_info' as key:value pairs into 'bid_info' empty dictionary

    bid_end = input("Are there any other bidders? yes(y) or no(n) ").lower() # Asks user if the bid must be ended

    # According to input in 'bid_end', the program will loop if there are more bidders or exit if no more bidders
    if bid_end == "y":
        continue_bidding = True
        print("\n" * 30)
    elif bid_end == "n":
        continue_bidding = False
    else:
        continue_bidding = True

# Test code to check if the 'bid_info' empty dictionary gets filled with each 'bidder_name' and 'bid_price' with each loop
# print(bid_info)

# Finding the maximum value in the 'bid_info' dictionary after the inputs and identifying its key (Name of Bidder) from key:value pair and storing it in 'highest_bidder'
highest_bidder = max(bid_info, key=bid_info.get)

# Finding the maximum value in the 'bid_info' dictionary after the inputs and identifying its value (Value of Bid) from key:value pair and storing it in 'highest_bid'
highest_bid = max(bid_info.values())

# Printing the highest bidder with his bid
print(f"The highest bid was placed by {highest_bidder} : {highest_bid} ")

