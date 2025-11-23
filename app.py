# Saif Enterprise - INGCO Tools Sales Report
# Task 1: Simple welcome message to test Python

print("Welcome to the Saif Enterprise INGCO Tools Sales Report!")

# End of Task 1

# Task 2: Ask user for sales input

tool_name = input("Enter the INGCO tool sold today (for example: drill, grinder): ")
price_input = input("Enter the price per unit in BDT: ")
quantity_input = input("Enter the number of units sold today: ")

# Task 3: Convert input to numbers and calculate totals
# Change task 3 to safely convert the price and quantity to numbers (Task 5)
try:
    price = float(price_input)      
    quantity = int(quantity_input) 
except ValueError:
    print("\nError: Please enter numbers only for price and quantity.")
    exit()

# Perform simple sales calculations
total_sales = price * quantity

# Daily TARGET
daily_sales_target = 100000
progress_percentage = (total_sales / daily_sales_target) * 100

# Task 4: Display results

print("\n----- Saif Enterprise Daily Sales Report -----")
print(f"Tool: {tool_name}")
print(f"Unit price: {price:.2f} BDT")
print(f"Quantity sold: {quantity}")
print(f"Total sales: {total_sales:.2f} BDT")
print(f"Daily sales target: {daily_sales_target:.2f} BDT")
print(f"Progress toward target: {progress_percentage:.1f}%")
print("---------------------------------------------")


