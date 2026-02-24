# List of student scores
scores = [25, 30, 32, 45, 60, 29, 80]

# Remove lowest 2 scores
scores.sort()
scores = scores[2:]

# Add grace marks of 5 to students scoring between 30–35
scores = [s + 5 if 30 <= s <= 35 else s for s in scores]

# Count students who passed (>= 40)
passed = len([s for s in scores if s >= 40])

# Display results
print("Updated Scores:", scores)
print("Number of Passed Students:", passed)