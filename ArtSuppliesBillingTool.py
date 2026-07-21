print("----------- Art Supplies Store -----------")

# PART 1: Define a function with no arguments to greet the customer
def greet_customers():
    print("Hello there, welcome to the art supplies store.")
    print("Get ready to fill your bags with amazing art supplies. We have everything every artists needs.")

# PART 2: Call the greet_customer function
greet_customers()

# PART 3: Ask for the price per item and the number of items bought
number_of_items_bought = int(input("Please enter the no. of items you have both: "))
price_per_item = float(input("Please enter the price for no. of items you've bought: "))

# PART 4: Define a function that takes arguments and returns the total cost
def calculate_total(price, items):
    product = price * items
    return product

# PART 5: Call calculate_total and store the value it returns & use a built-in function to round the total, then print it
total = round(calculate_total(price_per_item, number_of_items_bought))
print("The total amount you've to payed is: ", total)

# PART 6: Ask how much money the customer paid
amount_paid = float(input("Enter the amount you've paid in total: "))

# PART 7: Define a function that takes arguments and returns the change due
def calculate_change(paid, total):
    remaining_amount = total - paid
    return remaining_amount

# PART 8: Call calculate_change and store the value it returns
change_due = calculate_change(amount_paid, total)
rounded_change = round(change_due, 2)

# PART 9: Define a function that returns a thank you message based on items bought
def thank_you_message(items):
    if items >= 5:
        return "Great choice! You picked many art supplies! See you soon!"
    else:
        return "Thanks for shopping at the art suppleis store! Have a great day!"
    
# PART 10: Call thank_you_message and store the value it returns
closing_message = thank_you_message(number_of_items_bought)

# PART 11: Print the final art supplies receipt
print("")
print("===== ART SUPPLIES BILL =====")
print("Price Per Item:", price_per_item)
print("Items Bought:", number_of_items_bought)
print("Total Cost:", total)
print("Amount Paid:", amount_paid)
print("Change Due:", rounded_change)
print(closing_message)
print("=============================")

