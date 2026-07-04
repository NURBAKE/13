# Array (list) containing 10 last names
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]

def display_names(names_list):
    print("\n--- Names in Standard Order ---")
    for name in names_list:
        print(name)

def display_names_reverse(names_list):
    print("\n--- Names in Reverse Order ---")
    # Loop backwards through the indices without using built-in reverse methods
    for i in range(len(names_list) - 1, -1, -1):
        print(names_list[i])

# Execution
display_names(last_names)
display_names_reverse(last_names)