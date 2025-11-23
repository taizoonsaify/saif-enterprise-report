# Saif Enterprise - INGCO Tools Sales Report
# Task 1: Simple welcome message to test Python

print("Welcome to the Saif Enterprise INGCO Tools Sales Report!")

# End of Task 1

# Task 2: Ask user for sales input

tool_name = input("Enter the INGCO tool sold today (for example: drill, grinder): ")
price_input = input("Enter the price per unit in BDT: ")
quantity_input = input("Enter the number of units sold today: ")

# Task 3: Convert input to numbers and calculate totals

#Convert inputs to numeric types
price = float(price_input)
quantity = int(quantity_input)

# Perform simple sales calculations
total_sales = price * quantity

# Daily TARGET
# daily_sales_target = 100000
progress_percentage = (total_sales / daily_sales_target) * 100

