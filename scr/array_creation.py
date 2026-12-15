
import numpy as np
import csv
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
FILE_PATH = BASE_DIR / "dataset" / "players.csv"

# Read CSV file
with open(FILE_PATH, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("Total Records:", len(rows))
print("First Record:", rows[0])




# Extract columns into separate NumPy arrays

player_ids = np.array(
    [int(row["Player_ID"]) for row in rows]
)

player_names = np.array(
    [row["Player_Name"] for row in rows]
)

teams = np.array(
    [row["Team"] for row in rows]
)

matches = np.array(
    [int(row["Matches"]) for row in rows]
)

runs = np.array(
    [int(row["Runs"]) for row in rows]
)

wickets = np.array(
    [int(row["Wickets"]) for row in rows]
)

average = np.array(
    [float(row["Average"]) for row in rows]
)

strike_rate = np.array(
    [float(row["Strike_Rate"]) for row in rows]
)

centuries = np.array(
    [int(row["Centuries"]) for row in rows]
)

fifties = np.array(
    [int(row["Fifties"]) for row in rows]
)

print("NumPy arrays created successfully!")

print("Player IDs:", player_ids[:5])
print("Player Names:", player_names[:5])
print("Player Runs:", runs[:5])



print("\n--- ARRAY INFORMATION ---")

print("Player IDs Data Type:", player_ids.dtype)

print("Runs Data Type:", runs.dtype)

print("Player Names Data Type:", player_names.dtype)

print("Runs Dimensions:", runs.ndim)

print("Runs Shape:", runs.shape)

print("Runs Total Elements:", runs.size)

print("Total Players:", len(runs))

# Indexing means accessing a particular player's information.

# First player
print("First Player:", player_names[0])

# Tenth player
print("Tenth Player:", player_names[9])

# First player's runs
print("First Player Runs:", runs[0])

# Last player's runs
print("Last Player Runs:", runs[-1])

# Fifth player's wickets
print("Fifth Player Wickets:", wickets[4])

# Slicing means accessing a range of elements.

# First 10 players
print("First 10 Players:", player_names[:10])

# Runs of first 10 players
print("First 10 Runs:", runs[:10])

# Players from index 10 to 19
print("Players 11 to 20:", player_names[10:20])

# Last 5 players
print("Last 5 Players:", player_names[-5:])


# We have 100 players and 10 teams, with 10 players per team.

# Let's reshape player runs into a 10 × 10 matrix.

# Reshape runs into 10 rows and 10 columns

runs_matrix = runs.reshape(10, 10)

print("Original Shape:", runs.shape)

print("Reshaped Shape:", runs_matrix.shape)

print("\nRuns Matrix:")
print(runs_matrix)


# This is one of the most important NumPy concepts for Data Analysis.

# Business question: Which players scored more than 500 runs?

# Condition
high_scorers = runs > 500

# Apply Boolean mask
top_runs = runs[high_scorers]

print("Players scoring above 500 runs:")
print(top_runs)

print("Number of high scorers:", len(top_runs))


# Now practice a few additional operations using the same arrays.

# A. Sort player runs
sorted_runs = np.sort(runs)

print("Ascending Runs:")
print(sorted_runs)

print("Descending Runs:")
print(sorted_runs[::-1])

# B. Find minimum and maximum runs
print("Highest Runs:", np.max(runs))

print("Lowest Runs:", np.min(runs))

print("Total Runs:", np.sum(runs))

# C. Find players with maximum runs
max_index = np.argmax(runs)

print("Top Scorer:", player_names[max_index])

print("Runs:", runs[max_index])

# D. Create a two-dimensional player statistics array
player_statistics = np.column_stack((
    player_ids,
    matches,
    runs,
    wickets,
    average,
    strike_rate
))

print(player_statistics)

print("Shape:", player_statistics.shape)