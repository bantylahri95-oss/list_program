# List of product prices
cart = [1200, 2500, 1200, 800, 1500]

# Remove duplicate items
cart = list(set(cart))

# Calculate total amount
total = sum(cart)

# Apply 10% discount if total > 5000
if total > 5000:
    total = total * 0.90

# Add GST of 18%
total = total * 1.18

# Display final payable amount
print("Final Payable Amount:", total)