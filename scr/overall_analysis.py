
import csv
import numpy as np
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "players.csv"


def load_player_data():

    player_ids = []
    player_names = []
    teams = []
    matches = []
    runs = []
    wickets = []
    average = []
    strike_rate = []
    centuries = []
    fifties = []

    with open(DATASET_PATH, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            player_ids.append(int(row["Player_ID"]))
            player_names.append(row["Player_Name"])
            teams.append(row["Team"])
            matches.append(int(row["Matches"]))
            runs.append(int(row["Runs"]))
            wickets.append(int(row["Wickets"]))
            average.append(float(row["Average"]))
            strike_rate.append(float(row["Strike_Rate"]))
            centuries.append(int(row["Centuries"]))
            fifties.append(int(row["Fifties"]))

    return (
        np.array(player_ids),
        np.array(player_names),
        np.array(teams),
        np.array(matches),
        np.array(runs),
        np.array(wickets),
        np.array(average),
        np.array(strike_rate),
        np.array(centuries),
        np.array(fifties)
    )


(
    player_ids,
    player_names,
    teams,
    matches,
    runs,
    wickets,
    average,
    strike_rate,
    centuries,
    fifties
) = load_player_data()


print("Overall Player Dataset Loaded Successfully!")
print("Total Players:", len(player_names))



# Normalization Function

def normalize(array):

    minimum = np.min(array)
    maximum = np.max(array)

    if maximum == minimum:
        return np.zeros(len(array))

    return (
        (array - minimum) /
        (maximum - minimum)
    ) * 100


# Normalize batting and bowling metrics

normalized_runs = normalize(runs)
normalized_average = normalize(average)
normalized_strike_rate = normalize(strike_rate)

normalized_wickets = normalize(wickets)

print("\nNormalization Completed!")

print("Normalized Runs:", normalized_runs[:5])
print("Normalized Wickets:", normalized_wickets[:5])



# Batting Performance Score

batting_score = (
    0.40 * normalized_runs +
    0.35 * normalized_average +
    0.25 * normalized_strike_rate
)

print("\n========== BATTING PERFORMANCE ==========")

for i in range(5):
    print(
        player_names[i],
        "| Runs:", runs[i],
        "| Batting Score:", round(batting_score[i], 2)
    )



# Bowling Performance Score

wickets_per_match = np.divide(
    wickets,
    matches,
    out=np.zeros(len(wickets), dtype=float),
    where=matches != 0
)

normalized_wickets_per_match = normalize(wickets_per_match)

bowling_score = (
    0.70 * normalized_wickets +
    0.30 * normalized_wickets_per_match
)

print("\n========== BOWLING PERFORMANCE ==========")

for i in range(5):
    print(
        player_names[i],
        "| Wickets:", wickets[i],
        "| Wickets/Match:", round(wickets_per_match[i], 2),
        "| Bowling Score:", round(bowling_score[i], 2)
    )



# Overall Player Performance Score

overall_score = (
    0.50 * batting_score +
    0.50 * bowling_score
)

print("\n========== OVERALL PLAYER PERFORMANCE ==========")

for i in range(5):
    print(
        player_names[i],
        "| Batting:", round(batting_score[i], 2),
        "| Bowling:", round(bowling_score[i], 2),
        "| Overall:", round(overall_score[i], 2)
    )



# Top 10 Overall Players

top_10_indices = np.argsort(overall_score)[::-1][:10]

print("\n========== TOP 10 OVERALL PLAYERS ==========")

for rank, index in enumerate(top_10_indices, start=1):

    print(
        rank,
        player_names[index],
        "| Team:", teams[index],
        "| Runs:", runs[index],
        "| Wickets:", wickets[index],
        "| Overall Score:", round(overall_score[index], 2)
    )



# Player Role Classification

role_conditions = [
    (batting_score >= 50) & (bowling_score >= 50),
    batting_score > bowling_score,
    bowling_score > batting_score
]

role_choices = [
    "All-Rounder",
    "Batsman",
    "Bowler"
]

player_roles = np.select(
    role_conditions,
    role_choices,
    default="Balanced Player"
)

print("\n========== PLAYER ROLE ANALYSIS ==========")

for role in ["All-Rounder", "Batsman", "Bowler", "Balanced Player"]:

    count = np.count_nonzero(player_roles == role)

    print(role, ":", count, "players")



# Best Batsman

best_batsman_index = np.argmax(batting_score)

print("\n========== BEST BATSMAN ==========")
print("Name:", player_names[best_batsman_index])
print("Runs:", runs[best_batsman_index])
print("Batting Score:", round(batting_score[best_batsman_index], 2))


# Best Bowler

best_bowler_index = np.argmax(bowling_score)

print("\n========== BEST BOWLER ==========")
print("Name:", player_names[best_bowler_index])
print("Wickets:", wickets[best_bowler_index])
print("Bowling Score:", round(bowling_score[best_bowler_index], 2))


# Best All-Rounder among classified players

all_rounder_indices = np.where(player_roles == "All-Rounder")[0]

print("\n========== BEST ALL-ROUNDER ==========")

if len(all_rounder_indices) > 0:

    best_all_rounder = all_rounder_indices[
        np.argmax(overall_score[all_rounder_indices])
    ]

    print("Name:", player_names[best_all_rounder])
    print("Runs:", runs[best_all_rounder])
    print("Wickets:", wickets[best_all_rounder])
    print("Overall Score:", round(overall_score[best_all_rounder], 2))

else:
    print("No player meets the all-rounder criteria.")



# Overall Performance Categories

overall_conditions = [
    overall_score >= 75,
    (overall_score >= 50) & (overall_score < 75)
]

overall_choices = [
    "Excellent",
    "Good"
]

overall_category = np.select(
    overall_conditions,
    overall_choices,
    default="Developing"
)

print("\n========== OVERALL PERFORMANCE CATEGORIES ==========")

for category in ["Excellent", "Good", "Developing"]:

    count = np.count_nonzero(overall_category == category)

    print(category, ":", count, "players")



# Team-wise Overall Performance

unique_teams = np.unique(teams)

team_overall_scores = []

print("\n========== TEAM PERFORMANCE ==========")

for team in unique_teams:

    team_mask = teams == team

    average_score = np.mean(overall_score[team_mask])

    total_runs = np.sum(runs[team_mask])
    total_wickets = np.sum(wickets[team_mask])

    team_overall_scores.append(average_score)

    print(
        team,
        "| Runs:", total_runs,
        "| Wickets:", total_wickets,
        "| Average Overall Score:", round(average_score, 2)
    )

team_overall_scores = np.array(team_overall_scores)

best_team_index = np.argmax(team_overall_scores)

print("\nBest Overall Team:", unique_teams[best_team_index])
print(
    "Average Overall Score:",
    round(team_overall_scores[best_team_index], 2)
)



# Individual Overall Performance Report

def overall_player_report(player_name):

    player_index = np.where(player_names == player_name)[0]

    if len(player_index) == 0:
        print("Player not found!")
        return

    index = player_index[0]

    print("\n========== OVERALL PLAYER REPORT ==========")

    print("Player ID:", player_ids[index])
    print("Player Name:", player_names[index])
    print("Team:", teams[index])
    print("Matches:", matches[index])

    print("\n--- Batting ---")
    print("Runs:", runs[index])
    print("Average:", average[index])
    print("Strike Rate:", strike_rate[index])
    print("Centuries:", centuries[index])
    print("Fifties:", fifties[index])
    print("Batting Score:", round(batting_score[index], 2))

    print("\n--- Bowling ---")
    print("Wickets:", wickets[index])
    print("Wickets Per Match:", round(wickets_per_match[index], 2))
    print("Bowling Score:", round(bowling_score[index], 2))

    print("\n--- Overall ---")
    print("Player Role:", player_roles[index])
    print("Overall Score:", round(overall_score[index], 2))
    print("Performance Category:", overall_category[index])


# Test report
overall_player_report("Player_010")


