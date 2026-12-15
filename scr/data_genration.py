
import numpy as np
import csv
from pathlib import Path

# --------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------

rng = np.random.default_rng(42)

TOTAL_PLAYERS = 100

teams = [
    "Chennai Super Kings",
    "Mumbai Indians",
    "Royal Challengers Bengaluru",
    "Kolkata Knight Riders",
    "Rajasthan Royals",
    "Sunrisers Hyderabad",
    "Delhi Capitals",
    "Punjab Kings",
    "Gujarat Titans",
    "Lucknow Super Giants"
]

# --------------------------------
# 2. GENERATE PLAYER INFORMATION
# --------------------------------

player_ids = np.arange(1, TOTAL_PLAYERS + 1)

player_names = [
    f"Player_{i:03d}"
    for i in range(1, TOTAL_PLAYERS + 1)
]

player_teams = np.repeat(teams, 10)

# --------------------------------
# 3. GENERATE MATCH STATISTICS
# --------------------------------

matches = rng.integers(5, 21, TOTAL_PLAYERS)

runs = rng.integers(50, 1001, TOTAL_PLAYERS)

wickets = rng.integers(0, 36, TOTAL_PLAYERS)

# Number of dismissals used to calculate average
dismissals = rng.integers(1, 21, TOTAL_PLAYERS)

batting_average = np.round(
    runs / dismissals, 2
)

strike_rate = np.round(
    rng.uniform(80, 180, TOTAL_PLAYERS), 2
)

centuries = rng.integers(0, 5, TOTAL_PLAYERS)

fifties = rng.integers(0, 11, TOTAL_PLAYERS)

# --------------------------------
# 4. CREATE DATASET DIRECTORY
# --------------------------------

base_dir = Path(__file__).resolve().parent.parent

dataset_dir = base_dir / "dataset"

dataset_dir.mkdir(parents=True, exist_ok=True)

file_path = dataset_dir / "players.csv"

# --------------------------------
# 5. SAVE DATA INTO CSV
# --------------------------------

headers = [
    "Player_ID",
    "Player_Name",
    "Team",
    "Matches",
    "Runs",
    "Wickets",
    "Average",
    "Strike_Rate",
    "Centuries",
    "Fifties"
]

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(headers)

    for i in range(TOTAL_PLAYERS):

        writer.writerow([
            player_ids[i],
            player_names[i],
            player_teams[i],
            matches[i],
            runs[i],
            wickets[i],
            batting_average[i],
            strike_rate[i],
            centuries[i],
            fifties[i]
        ])

# --------------------------------
# 6. DISPLAY DATASET INFORMATION
# --------------------------------

print("=" * 50)
print("SPORTS PERFORMANCE ANALYSIS")
print("=" * 50)

print("Total Players:", TOTAL_PLAYERS)
print("Total Teams:", len(teams))

print("\nDataset Generated Successfully!")

print("File Location:", file_path)

print("\nFirst 5 Players:")

for i in range(5):
    print(
        player_ids[i],
        player_names[i],
        player_teams[i],
        matches[i],
        runs[i],
        wickets[i]
    )
