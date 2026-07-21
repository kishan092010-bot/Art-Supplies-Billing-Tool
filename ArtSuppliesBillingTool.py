print("----------- Art Supplies Store -----------")

def greet_customers():
    print("Hello there, welcome to the art supplies store.")
    print("Get ready to fill your bags with amazing art supplies. We have everything every artists needs.")

greet_customers()

number_of_items_bought = int(input("Please enter the no. of items you have both: "))
price_per_item = float(input("Please enter the price for no. of items you've bought: "))

def calculate_total(price, items):
    product = price * items
    return product
total = round(calculate_total(price_per_item, number_of_items_bought))

print("The total amount you've to payed is: ", total)

amount_paid = float(input("Enter the amount you've paid in total: "))

def calculate_change(paid, total):
    remaining_amount = total - paid
    return remaining_amount
change_due = calculate_change(amount_paid, total)
rounded_change = round(change_due, 2)

def thank_you_message(items):
    if items >= 5:
        return "Great choice! You picked many art supplies! See you soon!"
    else:
        return "Thanks for shopping at the art suppleis store! Have a great day!"
    
closing_message = thank_you_message(number_of_items_bought)

print("")
print("===== ART SUPPLIES BILL =====")
print("Price Per Item:", price_per_item)
print("Items Bought:", number_of_items_bought)
print("Total Cost:", total)
print("Amount Paid:", amount_paid)
print("Change Due:", rounded_change)
print(closing_message)
print("=============================")

