# 1 = Present, 0 = Absent
attendance = [1, 1, 0, 0, 1, 0, 0, 0, 1, 1]

# Calculate attendance percentage
percentage = (sum(attendance) / len(attendance)) * 100

# Check if attendance is below 75%
if percentage < 75:
    print("Attendance below 75%")

# Replace consecutive absences with warning flag
for i in range(len(attendance) - 1):
    if attendance[i] == 0 and attendance[i + 1] == 0:
        attendance[i] = "Warning"

# Display results
print("Attendance Percentage:", percentage)
print("Updated Attendance:", attendance)