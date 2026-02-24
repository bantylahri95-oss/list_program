# List of transactions
transactions = [20000, -5000, 15000, -2000, 8000, -12000]

# Calculate total balance
balance = sum(transactions)

# Find largest withdrawal (most negative value)
withdrawals = [t for t in transactions if t < 0]
largest_withdrawal = min(withdrawals)

# Count deposits greater than 10000
large_deposits = len([t for t in transactions if t > 10000])

# Display results
print("Total Balance:", balance)
print("Largest Withdrawal:", largest_withdrawal)
print("Deposits > 10000:", large_deposits)