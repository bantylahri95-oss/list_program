# List of employee salaries
salaries = [25000, 60000, 45000, 80000, 15000]

minimum_wage = 20000

# Remove salaries below minimum wage
salaries = [s for s in salaries if s >= minimum_wage]

# Add 5% bonus to salaries greater than 50000
salaries = [s * 1.05 if s > 50000 else s for s in salaries]

# Sort salaries in descending order
salaries.sort(reverse=True)

# Display results
print("Processed Salaries:", salaries)
print("Top 3 Highest Salaries:", salaries[:3])