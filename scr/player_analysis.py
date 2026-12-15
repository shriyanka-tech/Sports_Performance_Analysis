
import numpy as np
import csv
from pathlib import Path

# ----------------------------------
# 1. PROJECT CONFIGURATION
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

FILE_PATH = BASE_DIR / "dataset" / "players.csv"

# ----------------------------------
# 2. LOAD DATASET
# ----------------------------------

def load_dataset():

    with open(FILE_PATH, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        rows = list(reader)

    return rows


# ----------------------------------
# 3. CREATE NUMPY ARRAYS
# ----------------------------------

data = load_dataset()

player_ids = np.array(
    [int(row["Player_ID"]) for row in data]
)

player_names = np.array(
    [row["Player_Name"] for row in data]
)

teams = np.array(
    [row["Team"] for row in data]
)

matches = np.array(
    [int(row["Matches"]) for row in data]
)

runs = np.array(
    [int(row["Runs"]) for row in data]
)

wickets = np.array(
    [int(row["Wickets"]) for row in data]
)

average = np.array(
    [float(row["Average"]) for row in data]
)

strike_rate = np.array(
    [float(row["Strike_Rate"]) for row in data]
)

centuries = np.array(
    [int(row["Centuries"]) for row in data]
)

fifties = np.array(
    [int(row["Fifties"]) for row in data]
)

print("Dataset loaded successfully!")
print("Total Players:", len(player_ids))


# ----------------------------------
# 4. INDIVIDUAL PLAYER PROFILE
# ----------------------------------

def player_profile(player_name):

    index = np.where(player_names == player_name)[0]

    if len(index) == 0:
        print("Player not found!")
        return

    i = index[0]

    print("\n" + "=" * 45)
    print("INDIVIDUAL PLAYER PROFILE")
    print("=" * 45)

    print("Player ID:", player_ids[i])
    print("Player Name:", player_names[i])
    print("Team:", teams[i])

    print("Matches:", matches[i])
    print("Runs:", runs[i])
    print("Wickets:", wickets[i])

    print("Batting Average:", average[i])
    print("Strike Rate:", strike_rate[i])

    print("Centuries:", centuries[i])
    print("Fifties:", fifties[i])

    print("=" * 45)



# ----------------------------------
# 5. BATTING ANALYSIS
# ----------------------------------

def batting_analysis(player_name):

    index = np.where(player_names == player_name)[0]

    if len(index) == 0:
        print("Player not found!")
        return

    i = index[0]

    print("\n--- BATTING PERFORMANCE ---")

    print("Player:", player_names[i])

    print("Total Runs:", runs[i])

    print("Batting Average:", average[i])

    print("Strike Rate:", strike_rate[i])

    # Batting category

    if runs[i] >= 700 and strike_rate[i] >= 140:

        category = "Excellent Batsman"

    elif runs[i] >= 500 and strike_rate[i] >= 120:

        category = "Good Batsman"

    elif runs[i] >= 300:

        category = "Average Batsman"

    else:

        category = "Needs Improvement"

    print("Batting Category:", category)



# ----------------------------------
# 6. BOWLING ANALYSIS
# ----------------------------------

def bowling_analysis(player_name):

    index = np.where(player_names == player_name)[0]

    if len(index) == 0:
        print("Player not found!")
        return

    i = index[0]

    print("\n--- BOWLING PERFORMANCE ---")

    print("Player:", player_names[i])

    print("Matches:", matches[i])

    print("Total Wickets:", wickets[i])

    # Wickets per match

    wickets_per_match = (
        wickets[i] / matches[i]
    )

    print(
        "Wickets Per Match:",
        round(wickets_per_match, 2)
    )

    # Bowling category

    if wickets[i] >= 25:

        category = "Excellent Bowler"

    elif wickets[i] >= 15:

        category = "Good Bowler"

    elif wickets[i] >= 8:

        category = "Average Bowler"

    else:

        category = "Needs Improvement"

    print("Bowling Category:", category)



# ----------------------------------
# 7. PLAYER CONSISTENCY
# ----------------------------------

def consistency_analysis(player_name):

    index = np.where(player_names == player_name)[0]

    if len(index) == 0:
        print("Player not found!")
        return

    i = index[0]

    runs_per_match = runs[i] / matches[i]

    print("\n--- PRODUCTIVITY ANALYSIS ---")

    print("Player:", player_names[i])

    print(
        "Runs Per Match:",
        round(runs_per_match, 2)
    )

    if runs_per_match >= 50:

        print("Productivity: High")

    elif runs_per_match >= 30:

        print("Productivity: Moderate")

    else:

        print("Productivity: Low")



# ----------------------------------
# 8. NORMALIZATION FUNCTION
# ----------------------------------

def normalize(array):

    minimum = np.min(array)
    maximum = np.max(array)

    if maximum == minimum:
        return np.zeros(len(array))

    return (
        (array - minimum) /
        (maximum - minimum)
    ) * 100


# ----------------------------------
# 9. OVERALL PERFORMANCE SCORE
# ----------------------------------

normalized_runs = normalize(runs)

normalized_average = normalize(average)

normalized_strike_rate = normalize(strike_rate)

normalized_wickets = normalize(wickets)

performance_score = (

    normalized_runs * 0.40 +

    normalized_average * 0.25 +

    normalized_strike_rate * 0.20 +

    normalized_wickets * 0.15

)

# ----------------------------------
# 10. DISPLAY SELECTED PLAYER SCORE
# ----------------------------------

def overall_performance(player_name):

    index = np.where(player_names == player_name)[0]

    if len(index) == 0:
        print("Player not found!")
        return

    i = index[0]

    print("\n--- OVERALL PERFORMANCE ---")

    print("Player:", player_names[i])

    print(
        "Performance Score:",
        round(performance_score[i], 2)
    )

    if performance_score[i] >= 75:

        print("Rating: Excellent")

    elif performance_score[i] >= 50:

        print("Rating: Good")

    elif performance_score[i] >= 25:

        print("Rating: Average")

    else:

        print("Rating: Needs Improvement")



# ----------------------------------
# 11. MAIN EXECUTION
# ----------------------------------

if __name__ == "__main__":

    selected_player = "Player_010"

    player_profile(selected_player)

    batting_analysis(selected_player)

    bowling_analysis(selected_player)

    consistency_analysis(selected_player)

    overall_performance(selected_player)
