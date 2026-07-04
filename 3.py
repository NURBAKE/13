# Setup/Mock code to read from a text file or structure
# Assume a file named 'student_scores.txt' exists with format: LastName,Score
def load_data():
    # Mock dataset representing data loaded from file
    return ["Smith", "Johnson", "Williams", "Brown", "Jones"], [85, 92, 64, 95, 72]

def find_high_low(names, scores):
    # Tracking variables initialized as requested
    high_var = 0
    high_index = 0
    
    low_var = 999
    low_index = 0
    
    for i in range(len(scores)):
        # Check for highest
        if scores[i] > high_var:
            high_var = scores[i]
            high_index = i
            
        # Check for lowest
        if scores[i] < low_var:
            low_var = scores[i]
            low_index = i
            
    print(f"Highest Score: {names[high_index]} with a score of {high_var}")
    print(f"Lowest Score:  {names[low_index]} with a score of {low_var}")

# Execution
names_array, scores_array = load_data()
find_high_low(names_array, scores_array)