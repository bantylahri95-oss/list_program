# Product stock quantities
stock = [0, 5, 20, 8, 15, 0, 3]

# Remove items with 0 stock
stock = [s for s in stock if s > 0]

# Add 50 units to items below 10
stock = [s + 50 if s < 10 else s for s in stock]

# Calculate total inventory
total_inventory = sum(stock)

# Display results
print("Updated Stock:", stock)
print("Total Inventory:", total_inventory)