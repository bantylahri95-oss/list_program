# Daily temperatures
temps = [35, 42, 46, 39, 41, 30, 48]

# Find hottest and coldest day
hottest = max(temps)
coldest = min(temps)

# Count extreme days (> 40°C)
extreme_days = len([t for t in temps if t > 40])

# Replace temperatures above 45°C with "Heat Alert"
temps = ["Heat Alert" if t > 45 else t for t in temps]

# Display results
print("Hottest Temperature:", hottest)
print("Coldest Temperature:", coldest)
print("Extreme Days:", extreme_days)
print("Updated Temperatures:", temps)