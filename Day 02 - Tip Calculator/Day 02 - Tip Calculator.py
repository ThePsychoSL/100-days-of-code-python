print("Welcome to the Tip Calculator")
total_bill = float(input("What is the total bill? $"))
tip_percentage = int(input("How much tip would you like to give? 10,12, or 15? "))
bill_split = int(input("How many people to split the bill? "))

#bill amount per person without tip
individual_bill_amount = total_bill/bill_split

total_tip_amount = total_bill*(tip_percentage/100)
individual_tip_amount = total_tip_amount/bill_split

#final bill per person with tip
final_bill = individual_bill_amount + individual_tip_amount
print(f"Each person should pay ${round(final_bill,2)}")