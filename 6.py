# Helper routine to auto-create a mock text file for demonstration purposes
with open("batting_averages.txt", "w") as f:
    f.write("Judge,0.322\nWitt,0.332\nSoto,0.288\nOhtani,0.310\nGuerrero,0.323\n")

def load_and_display_batting():
    player_data = {}
    
    # Read and parse lines from file into dictionary
    with open("batting_averages.txt", "r") as file:
        for line in file:
            if line.strip():
                name, average = line.strip().split(",")
                player_data[name] = float(average)
                
    # Column formatting function output
    print(f"\n{'Player Name':<15}{'Batting Avg':>12}")
    print("-" * 27)
    for name, avg in player_data.items():
        print(f"{name:<15}{avg:>12.3f}")

# Execution
load_and_display_batting()