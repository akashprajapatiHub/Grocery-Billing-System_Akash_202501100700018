# Grocery Store Billing System
# Author: Akash
# Calculates total for 3 items, applies 10% discount if total > $50, shows final payable amount

# Accept price inputs for 3 different items
print("Enter prices for 3 grocery items:")
price1 = float(input("Enter price of item 1: $"))
price2 = float(input("Enter price of item 2: $"))
price3 = float(input("Enter price of item 3: $"))

# Calculate total cost
total_cost = price1 + price2 + price3

# Apply 10% discount if total exceeds $50
discount = 0.0
if total_cost > 50:
    discount = total_cost * 0.10

# Calculate final payable amount
final_amount = total_cost - discount

# Display results
print("\n--- Billing Summary ---")
print(f"Original Total: ${total_cost:.2f}")
if discount > 0:
    print(f"Discount (10%): ${discount:.2f}")
print(f"Final Payable Amount: ${final_amount:.2f}")


