# Student record dictionary containing a list of 3 grades per student
student_records = {
    "Alex": [80, 90, 85],
    "Blake": [95, 92, 88],
    "Charlie": [70, 80, 75],
    "Dana": [85, 85, 90],
    "Taylor": [90, 95, 100]
}

def calculate_student_averages(records):
    student_averages = {}
    for name, grades in records.items():
        total = 0
        for grade in grades:
            total += grade
        student_averages[name] = total / len(grades)
    return student_averages

# Calculate class averages for each of the three individual exam slots
def calculate_exam_averages(records):
    num_students = len(records)
    exam_totals = [0, 0, 0]
    
    for grades in records.values():
        exam_totals[0] += grades[0]
        exam_totals[1] += grades[1]
        exam_totals[2] += grades[2]
        
    return [exam_totals[0]/num_students, exam_totals[1]/num_students, exam_totals[2]/num_students]

# --- Display Output Layout ---
averages_dict = calculate_student_averages(student_records)
exam_averages = calculate_exam_averages(student_records)

print(f"{'Student Name':<15}{'Grade Average':>15}")
print("-" * 30)
for name, avg in averages_dict.items():
    print(f"{name:<15}{avg:>15.2f}")

print("\n" + "="*30)
print("Class Averages Per Exam Assignment:")
print(f"Exam 1 Average: {exam_averages[0]:.2f}")
print(f"Exam 2 Average: {exam_averages[1]:.2f}")
print(f"Exam 3 Average: {exam_averages[2]:.2f}")