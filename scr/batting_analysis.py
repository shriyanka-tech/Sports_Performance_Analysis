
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

with open(FILE_PATH, "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    data = list(reader)

print("Dataset loaded successfully!")

print("Total Players:", len(data))

# ----------------------------------
# 3. CREATE NUMPY ARRAYS
# ----------------------------------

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

print("Batting arrays created successfully!")



# ----------------------------------
# 4. OVERALL BATTING STATISTICS
# ----------------------------------

total_runs = np.sum(runs)

average_runs = np.mean(runs)

median_runs = np.median(runs)

highest_runs = np.max(runs)

lowest_runs = np.min(runs)

standard_deviation = np.std(runs)

print("\n--- OVERALL BATTING STATISTICS ---")

print("Total Runs:", total_runs)

print("Average Runs:", round(average_runs, 2))

print("Median Runs:", median_runs)

print("Highest Runs:", highest_runs)

print("Lowest Runs:", lowest_runs)

print(
    "Standard Deviation:",
    round(standard_deviation, 2)
)



# ----------------------------------
# 5. TOP 10 RUN SCORERS
# ----------------------------------

top_10_indices = np.argsort(runs)[::-1][:10]

print("\n--- TOP 10 RUN SCORERS ---")

for rank, index in enumerate(top_10_indices, start=1):

    print(
        rank,
        player_names[index],
        "| Team:",
        teams[index],
        "| Runs:",
        runs[index]
    )



# ----------------------------------
# 6. BATTING AVERAGE ANALYSIS
# ----------------------------------

highest_avg_index = np.argmax(average)

lowest_avg_index = np.argmin(average)

print("\n--- BATTING AVERAGE ANALYSIS ---")

print(
    "Highest Average Player:",
    player_names[highest_avg_index]
)

print(
    "Highest Average:",
    average[highest_avg_index]
)

print(
    "Lowest Average Player:",
    player_names[lowest_avg_index]
)

print(
    "Lowest Average:",
    average[lowest_avg_index]
)



# ----------------------------------
# 7. STRIKE RATE ANALYSIS
# ----------------------------------

average_strike_rate = np.mean(strike_rate)

highest_strike_rate = np.max(strike_rate)

lowest_strike_rate = np.min(strike_rate)

best_strike_index = np.argmax(strike_rate)

print("\n--- STRIKE RATE ANALYSIS ---")

print(
    "Average Strike Rate:",
    round(average_strike_rate, 2)
)

print(
    "Highest Strike Rate:",
    highest_strike_rate
)

print(
    "Lowest Strike Rate:",
    lowest_strike_rate
)

print(
    "Best Strike Rate Player:",
    player_names[best_strike_index]
)

# Top 10 strike rates

top_strike_indices = np.argsort(
    strike_rate
)[::-1][:10]

print("\n--- TOP 10 STRIKE RATE PLAYERS ---")

for rank, index in enumerate(top_strike_indices, start=1):

    print(
        rank,
        player_names[index],
        "|",
        strike_rate[index]
    )



# ----------------------------------
# 8. CENTURY ANALYSIS
# ----------------------------------

total_centuries = np.sum(centuries)

century_players = np.where(centuries > 0)[0]

players_with_centuries = np.count_nonzero(
    centuries > 0
)

print("\n--- CENTURY ANALYSIS ---")

print("Total Centuries:", total_centuries)

print(
    "Players with Centuries:",
    players_with_centuries
)

print("\nCentury Scorers:")

for index in century_players:

    print(
        player_names[index],
        "| Team:",
        teams[index],
        "| Centuries:",
        centuries[index]
    )


# ----------------------------------
# 9. FIFTY ANALYSIS
# ----------------------------------

total_fifties = np.sum(fifties)

players_with_fifties = np.count_nonzero(
    fifties > 0
)

print("\n--- FIFTY ANALYSIS ---")

print("Total Fifties:", total_fifties)

print("Players with Fifties:", players_with_fifties)



# ----------------------------------
# 10. RUN DISTRIBUTION ANALYSIS
# ----------------------------------

p25 = np.percentile(runs, 25)

p50 = np.percentile(runs, 50)

p75 = np.percentile(runs, 75)

p90 = np.percentile(runs, 90)

print("\n--- RUN DISTRIBUTION ---")

print("25th Percentile:", p25)

print("50th Percentile:", p50)

print("75th Percentile:", p75)

print("90th Percentile:", p90)



# ----------------------------------
# 11. BATTING PERFORMANCE CATEGORIES
# ----------------------------------

conditions = [

    (runs >= 700) & (strike_rate >= 140),

    (runs >= 500) & (strike_rate >= 130),

    (runs >= 300) & (strike_rate >= 110)

]

categories = [

    "Elite Batsman",

    "Excellent Batsman",

    "Good Batsman"

]

player_categories = np.select(

    conditions,

    categories,

    default="Developing Batsman"

)

print("\n--- BATTING CATEGORIES ---")

for category in categories + ["Developing Batsman"]:

    count = np.count_nonzero(
        player_categories == category
    )

    print(category, ":", count)



# ----------------------------------
# 12. NORMALIZATION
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
# 13. BATTING PERFORMANCE SCORE
# ----------------------------------

normalized_runs = normalize(runs)

normalized_average = normalize(average)

normalized_strike = normalize(strike_rate)

batting_score = (

    normalized_runs * 0.40 +

    normalized_average * 0.35 +

    normalized_strike * 0.25

)

# ----------------------------------
# 14. TOP 10 BATSMEN
# ----------------------------------

batting_ranking = np.argsort(
    batting_score
)[::-1][:10]

print("\n--- TOP 10 BATSMEN RANKING ---")

for rank, i in enumerate(batting_ranking, start=1):

    print(

        rank,

        player_names[i],

        "| Team:", teams[i],

        "| Score:", round(batting_score[i], 2)

    )



# ----------------------------------
# 15. INDIVIDUAL BATTING REPORT
# ----------------------------------

def batting_report(player_name):

    index = np.where(
        player_names == player_name
    )[0]

    if len(index) == 0:

        print("Player not found!")

        return

    i = index[0]

    print("\n" + "=" * 45)

    print("BATSMAN PERFORMANCE REPORT")

    print("=" * 45)

    print("Player:", player_names[i])

    print("Team:", teams[i])

    print("Matches:", matches[i])

    print("Runs:", runs[i])

    print("Average:", average[i])

    print("Strike Rate:", strike_rate[i])

    print("Centuries:", centuries[i])

    print("Fifties:", fifties[i])

    print("Category:", player_categories[i])

    print(
        "Batting Score:",
        round(batting_score[i], 2)
    )

    print("=" * 45)



# ----------------------------------
# 16. MAIN EXECUTION
# ----------------------------------

if __name__ == "__main__":

    print("\nSPORTS PERFORMANCE ANALYSIS")

    batting_report("Player_010")

    print("\nTOP 10 BATSMEN")

    for rank, i in enumerate(batting_ranking, start=1):

        print(
            rank,
            player_names[i],
            batting_score[i]
        )

    print("\nBATTERY ANALYSIS COMPLETED!")



