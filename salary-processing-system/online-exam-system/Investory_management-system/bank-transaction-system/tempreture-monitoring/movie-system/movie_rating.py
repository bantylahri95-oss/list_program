# List of ratings
ratings = [5, 4, 3, 6, 2, 1, 5, 0]

# Remove invalid ratings (only 1–5 allowed)
ratings = [r for r in ratings if 1 <= r <= 5]

# Calculate average rating
average = sum(ratings) / len(ratings)

# Count 5-star ratings
five_star = ratings.count(5)

# Sort ratings in ascending order
ratings.sort()

# Display results
print("Valid Ratings:", ratings)
print("Average Rating:", average)
print("5-Star Ratings:", five_star)