
import csv
import numpy as np
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "players.csv"


def load_bowling_data():

    player_ids = []
    player_names = []
    teams = []
    matches = []
    wickets = []

    with open(DATASET_PATH, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            player_ids.append(int(row["Player_ID"]))
            player_names.append(row["Player_Name"])
            teams.append(row["Team"])
            matches.append(int(row["Matches"]))
            wickets.append(int(row["Wickets"]))

    return (
        np.array(player_ids),
        np.array(player_names),
        np.array(teams),
        np.array(matches),
        np.array(wickets)
    )


# Load dataset
player_ids, player_names, teams, matches, wickets = load_bowling_data()

print("Bowling Dataset Loaded Successfully!")
print("Total Players:", len(player_names))
print("Wicket Array Shape:", wickets.shape)
print("First 5 Players:", player_names[:5])
print("First 5 Wickets:", wickets[:5])


# Overall Bowling Statistics

print("\n========== OVERALL BOWLING STATISTICS ==========")

print("Total Wickets:", np.sum(wickets))
print("Average Wickets:", round(np.mean(wickets), 2))
print("Median Wickets:", np.median(wickets))
print("Maximum Wickets:", np.max(wickets))
print("Minimum Wickets:", np.min(wickets))
print("Standard Deviation:", round(np.std(wickets), 2))

# Highest wicket taker
best_index = np.argmax(wickets)

print("\nHighest Wicket Taker:")
print("Player:", player_names[best_index])
print("Team:", teams[best_index])
print("Wickets:", wickets[best_index])

# Lowest wicket taker
lowest_index = np.argmin(wickets)

print("\nLowest Wicket Taker:")
print("Player:", player_names[lowest_index])
print("Wickets:", wickets[lowest_index])


# Top 10 Wicket Takers

print("\n========== TOP 10 WICKET TAKERS ==========")

top_10_indices = np.argsort(wickets)[::-1][:10]

for rank, index in enumerate(top_10_indices, start=1):

    print(
        rank,
        player_names[index],
        "| Team:", teams[index],
        "| Matches:", matches[index],
        "| Wickets:", wickets[index]
    )



# Wickets Per Match

wickets_per_match = np.divide(
    wickets,
    matches,
    out=np.zeros(len(wickets), dtype=float),
    where=matches != 0
)

print("\n========== WICKETS PER MATCH ==========")

for i in range(5):
    print(
        player_names[i],
        "| Wickets:", wickets[i],
        "| Matches:", matches[i],
        "| Wickets/Match:", round(wickets_per_match[i], 2)
    )

# Top 10 by wickets per match
rate_top_10 = np.argsort(wickets_per_match)[::-1][:10]

print("\nTOP 10 BY WICKETS PER MATCH")

for rank, index in enumerate(rate_top_10, start=1):
    print(
        rank,
        player_names[index],
        "| Wickets/Match:", round(wickets_per_match[index], 2)
    )


# Bowling Performance Categories

conditions = [
    wickets >= 25,
    (wickets >= 20) & (wickets < 25),
    (wickets >= 12) & (wickets < 20)
]

choices = [
    "Elite",
    "Excellent",
    "Good"
]

bowling_category = np.select(
    conditions,
    choices,
    default="Developing"
)

print("\n========== BOWLING CATEGORIES ==========")

for category in ["Elite", "Excellent", "Good", "Developing"]:

    count = np.count_nonzero(bowling_category == category)

    print(category, ":", count, "players")


# Team-wise Bowling Analysis

unique_teams = np.unique(teams)

team_total_wickets = []
team_average_wickets = []

print("\n========== TEAM-WISE BOWLING ANALYSIS ==========")

for team in unique_teams:

    team_mask = teams == team

    total = np.sum(wickets[team_mask])
    average = np.mean(wickets[team_mask])

    team_total_wickets.append(total)
    team_average_wickets.append(average)

    print(
        team,
        "| Total Wickets:", total,
        "| Average Wickets:", round(average, 2)
    )

team_total_wickets = np.array(team_total_wickets)
team_average_wickets = np.array(team_average_wickets)

best_team_index = np.argmax(team_total_wickets)

print("\nBest Bowling Team:", unique_teams[best_team_index])
print("Total Wickets:", team_total_wickets[best_team_index])



# Normalization Function

def normalize(array):

    minimum = np.min(array)
    maximum = np.max(array)

    if maximum == minimum:
        return np.zeros(len(array))

    return ((array - minimum) / (maximum - minimum)) * 100


# Custom Bowling Score

normalized_wickets = normalize(wickets)
normalized_rate = normalize(wickets_per_match)

bowling_score = (
    0.70 * normalized_wickets +
    0.30 * normalized_rate
)

print("\n========== BOWLING PERFORMANCE RANKING ==========")

top_bowlers = np.argsort(bowling_score)[::-1][:10]

for rank, index in enumerate(top_bowlers, start=1):

    print(
        rank,
        player_names[index],
        "| Wickets:", wickets[index],
        "| Wickets/Match:", round(wickets_per_match[index], 2),
        "| Score:", round(bowling_score[index], 2)
    )



# Individual Bowling Report

def bowling_report(player_name):

    player_index = np.where(player_names == player_name)[0]

    if len(player_index) == 0:
        print("Player not found!")
        return

    index = player_index[0]

    print("\n========== PLAYER BOWLING REPORT ==========")

    print("Player Name:", player_names[index])
    print("Player ID:", player_ids[index])
    print("Team:", teams[index])
    print("Matches:", matches[index])
    print("Total Wickets:", wickets[index])
    print("Wickets Per Match:", round(wickets_per_match[index], 2))
    print("Bowling Category:", bowling_category[index])
    print("Bowling Score:", round(bowling_score[index], 2))


# Test individual player report
bowling_report("Player_010")
