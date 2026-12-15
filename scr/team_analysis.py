
import numpy as np
import csv
from pathlib import Path

# --------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

FILE_PATH = BASE_DIR / "dataset" / "players.csv"

# --------------------------------
# 2. LOAD CSV DATASET
# --------------------------------

with open(FILE_PATH, "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    data = list(reader)

print("Dataset loaded successfully!")
print("Total Players:", len(data))

# --------------------------------
# 3. CREATE NUMPY ARRAYS
# --------------------------------

player_names = np.array(
    [row["Player_Name"] for row in data]
)

teams = np.array(
    [row["Team"] for row in data]
)

runs = np.array(
    [int(row["Runs"]) for row in data]
)

wickets = np.array(
    [int(row["Wickets"]) for row in data]
)

matches = np.array(
    [int(row["Matches"]) for row in data]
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

print("NumPy arrays created successfully!")



# --------------------------------
# 4. IDENTIFY UNIQUE TEAMS
# --------------------------------

unique_teams = np.unique(teams)

print("\nTOTAL TEAMS:", len(unique_teams))

print("\nTEAM LIST:")

for team in unique_teams:
    print(team)



# --------------------------------
# 5. TOTAL RUNS BY TEAM
# --------------------------------

team_total_runs = []

for team in unique_teams:

    mask = teams == team

    total = np.sum(runs[mask])

    team_total_runs.append(total)

team_total_runs = np.array(team_total_runs)

print("\n--- TOTAL RUNS BY TEAM ---")

for i, team in enumerate(unique_teams):

    print(team, ":", team_total_runs[i])



# --------------------------------
# 6. AVERAGE RUNS BY TEAM
# --------------------------------

team_average_runs = []

for team in unique_teams:

    mask = teams == team

    avg = np.mean(runs[mask])

    team_average_runs.append(avg)

team_average_runs = np.array(team_average_runs)

print("\n--- TEAM AVERAGE RUNS ---")

for i, team in enumerate(unique_teams):

    print(
        team,
        ":",
        round(team_average_runs[i], 2)
    )



# --------------------------------
# 7. TOTAL WICKETS BY TEAM
# --------------------------------

team_total_wickets = []

for team in unique_teams:

    mask = teams == team

    total = np.sum(wickets[mask])

    team_total_wickets.append(total)

team_total_wickets = np.array(team_total_wickets)

print("\n--- TEAM TOTAL WICKETS ---")

for i, team in enumerate(unique_teams):

    print(team, ":", team_total_wickets[i])



# --------------------------------
# 8. AVERAGE STRIKE RATE BY TEAM
# --------------------------------

team_average_strike_rate = []

for team in unique_teams:

    mask = teams == team

    avg = np.mean(strike_rate[mask])

    team_average_strike_rate.append(avg)

team_average_strike_rate = np.array(
    team_average_strike_rate
)

print("\n--- TEAM STRIKE RATE ---")

for i, team in enumerate(unique_teams):

    print(
        team,
        ":",
        round(team_average_strike_rate[i], 2)
    )



# --------------------------------
# 9. TEAM CENTURIES
# --------------------------------

team_centuries = []

for team in unique_teams:

    mask = teams == team

    total = np.sum(centuries[mask])

    team_centuries.append(total)

team_centuries = np.array(team_centuries)


# --------------------------------
# 10. TEAM FIFTIES
# --------------------------------

team_fifties = []

for team in unique_teams:

    mask = teams == team

    total = np.sum(fifties[mask])

    team_fifties.append(total)

team_fifties = np.array(team_fifties)


print("\n--- TEAM BATTING MILESTONES ---")

for i, team in enumerate(unique_teams):

    print(
        team,
        "| Centuries:",
        team_centuries[i],
        "| Fifties:",
        team_fifties[i]
    )



# --------------------------------
# 11. BEST PERFORMING TEAMS
# --------------------------------

# Highest total runs

best_batting_index = np.argmax(team_total_runs)

best_batting_team = unique_teams[best_batting_index]


# Highest total wickets

best_bowling_index = np.argmax(team_total_wickets)

best_bowling_team = unique_teams[best_bowling_index]


# Highest average strike rate

best_strike_index = np.argmax(
    team_average_strike_rate
)

best_strike_team = unique_teams[best_strike_index]


print("\n--- TEAM PERFORMANCE LEADERS ---")

print("Best Batting Team:", best_batting_team)

print("Best Bowling Team:", best_bowling_team)

print("Best Strike Rate Team:", best_strike_team)



# --------------------------------
# 12. TEAM RANKING
# --------------------------------

ranking = np.argsort(team_total_runs)[::-1]

print("\n--- TEAM RUNS RANKING ---")

for rank, index in enumerate(ranking, start=1):

    print(
        rank,
        ".",
        unique_teams[index],
        "-",
        team_total_runs[index],
        "Runs"
    )



# --------------------------------
# 13. TEAM PERFORMANCE MATRIX
# --------------------------------

team_performance = np.column_stack((

    team_total_runs,

    team_average_runs,

    team_total_wickets,

    team_average_strike_rate,

    team_centuries,

    team_fifties

))

print("\n--- TEAM PERFORMANCE MATRIX ---")

print(team_performance)

print("\nMatrix Shape:", team_performance.shape)



# --------------------------------
# 14. TEAM SUMMARY FUNCTION
# --------------------------------

def team_summary(team_name):

    index = np.where(unique_teams == team_name)[0]

    if len(index) == 0:

        print("Team not found!")

        return

    i = index[0]

    mask = teams == team_name

    print("\n" + "=" * 50)

    print("TEAM PERFORMANCE REPORT")

    print("=" * 50)

    print("Team:", team_name)

    print("Total Players:", np.sum(mask))

    print("Total Matches Played:", np.sum(matches[mask]))

    print("Total Runs:", team_total_runs[i])

    print(
        "Average Runs:",
        round(team_average_runs[i], 2)
    )

    print("Total Wickets:", team_total_wickets[i])

    print(
        "Average Strike Rate:",
        round(team_average_strike_rate[i], 2)
    )

    print("Total Centuries:", team_centuries[i])

    print("Total Fifties:", team_fifties[i])

    print("=" * 50)



# --------------------------------
# 15. MAIN EXECUTION
# --------------------------------

if __name__ == "__main__":

    print("\nSPORTS PERFORMANCE ANALYSIS")

    # Display one team report

    team_summary("Chennai Super Kings")

    # Display all team rankings

    print("\nFINAL TEAM RANKINGS")

    for rank, index in enumerate(ranking, start=1):

        print(
            f"{rank}. {unique_teams[index]} "
            f"- {team_total_runs[index]} runs"
        )


