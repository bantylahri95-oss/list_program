# List of team points
points = [45, 60, -10, 75, 30]

# Replace negative points with 0
points = [p if p >= 0 else 0 for p in points]

# Sort leaderboard in descending order
points.sort(reverse=True)

# Find winner and runner-up
winner = points[0]
runner_up = points[1]

# Display results
print("Leaderboard:", points)
print("Winner Points:", winner)
print("Runner-up Points:", runner_up)