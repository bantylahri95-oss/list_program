# List of student marks
marks = [95, 88, 102, -5, 76, 88, 67, 100]

# Remove invalid marks (less than 0 or greater than 100)
marks = [m for m in marks if 0 <= m <= 100]

# Calculate average marks
average = sum(marks) / len(marks)

# Find topper(s)
top_score = max(marks)
toppers = [m for m in marks if m == top_score]

# Assign grade based on average
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "D"

# Display results
print("Valid Marks:", marks)
print("Average:", average)
print("Topper(s):", toppers)
print("Grade:", grade)