
import csv
import numpy as np
from pathlib import Path
import time

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "players.csv"

# Load dataset
def load_data():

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
) = load_data()

print("Dataset Loaded Successfully!")
print("Total Players:", len(player_names))



# Advanced Boolean Filtering

print("\n========== ADVANCED PLAYER FILTERING ==========")

# Condition 1: High run scorers
high_run_mask = runs > 500

print("\nPlayers with more than 500 runs:")

for i in np.where(high_run_mask)[0]:
    print(player_names[i], "| Runs:", runs[i])


# Condition 2: High wicket takers
high_wicket_mask = wickets > 15

print("\nPlayers with more than 15 wickets:")

for i in np.where(high_wicket_mask)[0]:
    print(player_names[i], "| Wickets:", wickets[i])


# Condition 3: Strong batting average
high_average_mask = average > 40

print("\nPlayers with batting average above 40:")

for i in np.where(high_average_mask)[0]:
    print(player_names[i], "| Average:", average[i])


# Condition 4: High strike rate
high_strike_rate_mask = strike_rate > 130

print("\nPlayers with strike rate above 130:")

for i in np.where(high_strike_rate_mask)[0]:
    print(player_names[i], "| Strike Rate:", strike_rate[i])



# Multiple Condition Filtering

print("\n========== MULTIPLE CONDITION SEARCH ==========")

all_rounder_mask = (
    (runs > 500) &
    (wickets >= 10) &
    (average > 35)
)

selected_indices = np.where(all_rounder_mask)[0]

print("Matching Players:", len(selected_indices))

for index in selected_indices:

    print(
        player_names[index],
        "| Team:", teams[index],
        "| Runs:", runs[index],
        "| Wickets:", wickets[index],
        "| Average:", average[index]
    )


# OR condition: Players with either high runs or high wickets

star_player_mask = (runs > 600) | (wickets > 20)

print("\nPlayers with more than 600 runs OR more than 20 wickets:")

for index in np.where(star_player_mask)[0]:
    print(player_names[index])



# Structured Array

player_dtype = [
    ("Player_ID", "i4"),
    ("Player_Name", "U30"),
    ("Team", "U20"),
    ("Matches", "i4"),
    ("Runs", "i4"),
    ("Wickets", "i4"),
    ("Average", "f8"),
    ("Strike_Rate", "f8")
]

player_data = np.zeros(len(player_ids), dtype=player_dtype)

player_data["Player_ID"] = player_ids
player_data["Player_Name"] = player_names
player_data["Team"] = teams
player_data["Matches"] = matches
player_data["Runs"] = runs
player_data["Wickets"] = wickets
player_data["Average"] = average
player_data["Strike_Rate"] = strike_rate

print("\n========== STRUCTURED ARRAY ==========")

print("Array Shape:", player_data.shape)
print("Array Data Type:", player_data.dtype)

print("\nFirst 5 Records:")

print(player_data[:5])

print("\nPlayer Names:")
print(player_data["Player_Name"][:5])

print("\nPlayer Runs:")
print(player_data["Runs"][:5])



# Vectorized Calculations

print("\n========== VECTORIZED CALCULATIONS ==========")

runs_per_match = np.divide(
    runs,
    matches,
    out=np.zeros(len(runs), dtype=float),
    where=matches != 0
)

wickets_per_match = np.divide(
    wickets,
    matches,
    out=np.zeros(len(wickets), dtype=float),
    where=matches != 0
)

centuries_per_match = np.divide(
    centuries,
    matches,
    out=np.zeros(len(centuries), dtype=float),
    where=matches != 0
)

fifties_per_match = np.divide(
    fifties,
    matches,
    out=np.zeros(len(fifties), dtype=float),
    where=matches != 0
)

print("Runs Per Match:", np.round(runs_per_match[:5], 2))
print("Wickets Per Match:", np.round(wickets_per_match[:5], 2))
print("Centuries Per Match:", np.round(centuries_per_match[:5], 3))
print("Fifties Per Match:", np.round(fifties_per_match[:5], 3))



# Multi-Column Sorting

print("\n========== MULTI-COLUMN PLAYER RANKING ==========")

sorted_indices = np.lexsort(
    (-average, -runs)
)

for rank, index in enumerate(sorted_indices[:10], start=1):

    print(
        rank,
        player_names[index],
        "| Runs:", runs[index],
        "| Average:", average[index]
    )


# Sort by wickets first, then matches ascending
bowling_indices = np.lexsort((matches, -wickets))

print("\nTOP 10 BOWLERS BY WICKETS")

for rank, index in enumerate(bowling_indices[:10], start=1):

    print(
        rank,
        player_names[index],
        "| Wickets:", wickets[index],
        "| Matches:", matches[index]
    )



# NumPy Team Aggregation

print("\n========== NUMPY TEAM AGGREGATION ==========")

unique_teams, team_codes = np.unique(
    teams,
    return_inverse=True
)

team_player_count = np.bincount(team_codes)

team_total_runs = np.bincount(
    team_codes,
    weights=runs
)

team_total_wickets = np.bincount(
    team_codes,
    weights=wickets
)

team_average_runs = team_total_runs / team_player_count

team_average_wickets = team_total_wickets / team_player_count

for i, team in enumerate(unique_teams):

    print(
        team,
        "| Players:", team_player_count[i],
        "| Total Runs:", int(team_total_runs[i]),
        "| Average Runs:", round(team_average_runs[i], 2),
        "| Total Wickets:", int(team_total_wickets[i]),
        "| Average Wickets:", round(team_average_wickets[i], 2)
    )



# Combined Performance Matrix

performance_matrix = np.column_stack((
    matches,
    runs,
    wickets,
    average,
    strike_rate,
    runs_per_match,
    wickets_per_match
))

print("\n========== PERFORMANCE MATRIX ==========")

print("Matrix Shape:", performance_matrix.shape)

print("\nFirst 5 Players:")
print(np.round(performance_matrix[:5], 2))

print("\nColumn-wise Mean:")
print(np.round(np.mean(performance_matrix, axis=0), 2))

print("\nColumn-wise Maximum:")
print(np.round(np.max(performance_matrix, axis=0), 2))



# Performance Comparison

large_runs = np.tile(runs, 10000)
large_matches = np.tile(matches, 10000)

print("\n========== PERFORMANCE COMPARISON ==========")

# Python loop calculation

start_time = time.perf_counter()

loop_result = []

for i in range(len(large_runs)):

    loop_result.append(
        large_runs[i] / large_matches[i]
    )

loop_time = time.perf_counter() - start_time


# NumPy vectorized calculation

start_time = time.perf_counter()

numpy_result = large_runs / large_matches

numpy_time = time.perf_counter() - start_time


print("Total Records:", len(large_runs))

print("Python Loop Time:", round(loop_time, 6), "seconds")

print("NumPy Vectorized Time:", round(numpy_time, 6), "seconds")

if numpy_time > 0:

    print(
        "Speedup:",
        round(loop_time / numpy_time, 2),
        "times"
    )

# Verify results
print(
    "Results Match:",
    np.allclose(loop_result, numpy_result)
)



# Export Filtered Players

print("\n========== EXPORT FILTERED PLAYERS ==========")

export_mask = (
    (runs > 500) &
    (wickets >= 10) &
    (average > 35)
)

export_indices = np.where(export_mask)[0]

OUTPUT_DIR = BASE_DIR / "outputs" / "reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "selected_players.csv"

with open(
    OUTPUT_PATH,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Player_ID",
        "Player_Name",
        "Team",
        "Matches",
        "Runs",
        "Wickets",
        "Average",
        "Strike_Rate",
        "Runs_Per_Match",
        "Wickets_Per_Match"
    ])

    for index in export_indices:

        writer.writerow([
            player_ids[index],
            player_names[index],
            teams[index],
            matches[index],
            runs[index],
            wickets[index],
            average[index],
            strike_rate[index],
            round(runs_per_match[index], 2),
            round(wickets_per_match[index], 2)
        ])


print("Export Completed!")
print("Selected Players:", len(export_indices))
print("File Location:", OUTPUT_PATH)


