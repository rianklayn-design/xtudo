# 1. Opens the file jugadores.txt for reading.
file = open("jogadores.txt", "r", encoding="utf-8")
lines = file.readlines()
file.close()

# 2. Initialize the variables for the search.
highest_score = 0
best_player = ""

# 3. Iterates through all lines of the file.
for line in lines:
    clean_line = line.strip()
    
    # Ignora linhas em branco ou sem vírgula
    if not clean_line or "," not in clean_line:
        continue

    # Separates the name from the score
    name, pts = clean_line.split(",")

    # Remove extra space
    name = name.strip()
    pts = pts.strip()

    # 4. Compare the scores
    if int(pts) > highest_score:
        highest_score = int(pts)
        best_player = name

# 5. Displays the final result in the terminal.
print(f'Best player: {best_player} with {highest_score} points')