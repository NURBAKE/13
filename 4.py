# Student roster dictionary
student_grades = {
    "Alex": 88,
    "Blake": 92,
    "Charlie": 79,
    "Dana": 85,
    "Taylor": 94
}

# Display headers
print(f"{'Student Name':<15}{'Grade':>8}")
print("-" * 23)

total_score = 0
count = 0

for name, grade in student_grades.items():
    print(f"{name:<15}{grade:>8.1f}")
    total_score += grade
    count += 1

# Calculate and display class average
class_average = total_score / count
print("-" * 23)
print(f"{'Class Average:':<15}{class_average:>8.2f}")