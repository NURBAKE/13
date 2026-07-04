# Parallel arrays
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
exam_scores = [85, 92, 78, 64, 95, 88, 72, 81, 90, 67]

def display_student_data(names, scores):
    print(f"\n{'Last Name':<15}{'Score':>5}")
    print("-" * 20)
    for i in range(len(names)):
        print(f"{names[i]:<15}{scores[i]:>5}")

def display_student_data_reverse(names, scores):
    print(f"\n{'Last Name (Reverse)':<25}{'Score':>5}")
    print("-" * 30)
    for i in range(len(names) - 1, -1, -1):
        print(f"{names[i]:<25}{scores[i]:>5}")

# Execution
display_student_data(last_names, exam_scores)
display_student_data_reverse(last_names, exam_scores)