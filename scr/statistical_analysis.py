
import csv
import numpy as np
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "players.csv"

# Load dataset
def load_data():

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

print("Statistical Dataset Loaded Successfully!")
print("Total Players:", len(player_names))


# Descriptive Statistics

def descriptive_statistics(name, data):

    print(f"\n========== {name.upper()} STATISTICS ==========")

    print("Total:", np.sum(data))
    print("Mean:", round(np.mean(data), 2))
    print("Median:", round(np.median(data), 2))
    print("Minimum:", np.min(data))
    print("Maximum:", np.max(data))
    print("Variance:", round(np.var(data), 2))
    print("Standard Deviation:", round(np.std(data), 2))


descriptive_statistics("Runs", runs)
descriptive_statistics("Wickets", wickets)
descriptive_statistics("Batting Average", average)
descriptive_statistics("Strike Rate", strike_rate)



# Percentile Analysis

def percentile_analysis(name, data):

    print(f"\n========== {name.upper()} PERCENTILES ==========")

    p25 = np.percentile(data, 25)
    p50 = np.percentile(data, 50)
    p75 = np.percentile(data, 75)
    p90 = np.percentile(data, 90)

    print("25th Percentile:", round(p25, 2))
    print("50th Percentile:", round(p50, 2))
    print("75th Percentile:", round(p75, 2))
    print("90th Percentile:", round(p90, 2))

    print("Q1:", round(p25, 2))
    print("Q2:", round(p50, 2))
    print("Q3:", round(p75, 2))

    return p25, p50, p75


runs_q1, runs_q2, runs_q3 = percentile_analysis("Runs", runs)

wickets_q1, wickets_q2, wickets_q3 = percentile_analysis(
    "Wickets", wickets
)



# Correlation Analysis

print("\n========== CORRELATION ANALYSIS ==========")

correlation_matrix = np.corrcoef(
    np.array([
        runs,
        wickets,
        average,
        strike_rate
    ])
)

metrics = [
    "Runs",
    "Wickets",
    "Average",
    "Strike Rate"
]

print("\nCorrelation Matrix:")

print("             ", metrics)

for i, metric in enumerate(metrics):

    print(
        metric,
        np.round(correlation_matrix[i], 2)
    )


# Individual correlations

print("\nRuns vs Average:",
      round(np.corrcoef(runs, average)[0, 1], 2))

print("Runs vs Strike Rate:",
      round(np.corrcoef(runs, strike_rate)[0, 1], 2))

print("Runs vs Wickets:",
      round(np.corrcoef(runs, wickets)[0, 1], 2))



# Covariance Analysis

print("\n========== COVARIANCE ANALYSIS ==========")

covariance_matrix = np.cov(
    np.array([
        runs,
        wickets,
        average,
        strike_rate
    ])
)

print("Covariance Matrix:")
print(np.round(covariance_matrix, 2))



# Outlier Detection using IQR

def detect_outliers(name, data):

    q1 = np.percentile(data, 25)
    q3 = np.percentile(data, 75)

    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outlier_mask = (
        (data < lower_limit) |
        (data > upper_limit)
    )

    outlier_indices = np.where(outlier_mask)[0]

    print(f"\n========== {name.upper()} OUTLIERS ==========")

    print("Q1:", round(q1, 2))
    print("Q3:", round(q3, 2))
    print("IQR:", round(iqr, 2))
    print("Lower Limit:", round(lower_limit, 2))
    print("Upper Limit:", round(upper_limit, 2))

    print("Number of Outliers:", len(outlier_indices))

    for index in outlier_indices:

        print(
            player_names[index],
            "| Team:", teams[index],
            "| Value:", data[index]
        )


detect_outliers("Runs", runs)
detect_outliers("Wickets", wickets)



# Runs Distribution

print("\n========== RUNS DISTRIBUTION ==========")

run_counts, run_bins = np.histogram(runs, bins=5)

for i in range(len(run_counts)):

    print(
        int(run_bins[i]),
        "to",
        int(run_bins[i + 1]),
        ":",
        run_counts[i],
        "players"
    )


# Wickets Distribution

print("\n========== WICKETS DISTRIBUTION ==========")

wicket_counts, wicket_bins = np.histogram(wickets, bins=5)

for i in range(len(wicket_counts)):

    print(
        int(wicket_bins[i]),
        "to",
        int(wicket_bins[i + 1]),
        ":",
        wicket_counts[i],
        "players"
    )



# Team Statistical Comparison

unique_teams = np.unique(teams)

team_avg_runs = []
team_avg_wickets = []
team_avg_batting_average = []
team_run_std = []

print("\n========== TEAM STATISTICAL COMPARISON ==========")

for team in unique_teams:

    team_mask = teams == team

    team_runs = runs[team_mask]
    team_wickets = wickets[team_mask]
    team_average = average[team_mask]

    avg_runs = np.mean(team_runs)
    avg_wickets = np.mean(team_wickets)
    avg_batting = np.mean(team_average)
    run_std = np.std(team_runs)

    team_avg_runs.append(avg_runs)
    team_avg_wickets.append(avg_wickets)
    team_avg_batting_average.append(avg_batting)
    team_run_std.append(run_std)

    print(
        "\nTeam:", team,
        "\nAverage Runs:", round(avg_runs, 2),
        "\nAverage Wickets:", round(avg_wickets, 2),
        "\nAverage Batting Average:", round(avg_batting, 2),
        "\nRuns Standard Deviation:", round(run_std, 2)
    )


team_avg_runs = np.array(team_avg_runs)
team_avg_wickets = np.array(team_avg_wickets)
team_avg_batting_average = np.array(team_avg_batting_average)
team_run_std = np.array(team_run_std)


# Best teams by average metrics

print("\n========== TEAM LEADERS ==========")

print(
    "Best Team by Average Runs:",
    unique_teams[np.argmax(team_avg_runs)]
)

print(
    "Best Team by Average Wickets:",
    unique_teams[np.argmax(team_avg_wickets)]
)

print(
    "Best Team by Average Batting Average:",
    unique_teams[np.argmax(team_avg_batting_average)]
)



# Automatic Statistical Insights

print("\n========== AUTOMATIC PERFORMANCE INSIGHTS ==========")

# Highest run scorer
highest_run_index = np.argmax(runs)

print(
    "Highest Run Scorer:",
    player_names[highest_run_index],
    "with",
    runs[highest_run_index],
    "runs"
)

# Highest wicket taker
highest_wicket_index = np.argmax(wickets)

print(
    "Highest Wicket Taker:",
    player_names[highest_wicket_index],
    "with",
    wickets[highest_wicket_index],
    "wickets"
)

# Average runs comparison
print(
    "Average Runs per Player:",
    round(np.mean(runs), 2)
)

# Average wickets comparison
print(
    "Average Wickets per Player:",
    round(np.mean(wickets), 2)
)

# Players above average runs
above_average_runs = runs > np.mean(runs)

print(
    "Players Above Average Runs:",
    np.count_nonzero(above_average_runs)
)

# Players above average wickets
above_average_wickets = wickets > np.mean(wickets)

print(
    "Players Above Average Wickets:",
    np.count_nonzero(above_average_wickets)
)

# Correlation interpretation
runs_average_corr = np.corrcoef(runs, average)[0, 1]

if runs_average_corr > 0:
    print("Runs and batting average have a positive correlation.")
elif runs_average_corr < 0:
    print("Runs and batting average have a negative correlation.")
else:
    print("Runs and batting average have no linear correlation.")



# Save Statistical Report

REPORT_DIR = BASE_DIR / "outputs" / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

REPORT_PATH = REPORT_DIR / "statistical_report.txt"

with open(REPORT_PATH, "w", encoding="utf-8") as file:

    file.write("SPORTS PERFORMANCE ANALYSIS\n")
    file.write("STATISTICAL ANALYSIS REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write(f"Total Players: {len(player_names)}\n")
    file.write(f"Total Runs: {np.sum(runs)}\n")
    file.write(f"Total Wickets: {np.sum(wickets)}\n")

    file.write(
        f"Average Runs: {np.mean(runs):.2f}\n"
    )

    file.write(
        f"Average Wickets: {np.mean(wickets):.2f}\n"
    )

    file.write(
        f"Median Runs: {np.median(runs):.2f}\n"
    )

    file.write(
        f"Median Wickets: {np.median(wickets):.2f}\n"
    )

    file.write(
        f"Runs Standard Deviation: {np.std(runs):.2f}\n"
    )

    file.write(
        f"Wickets Standard Deviation: {np.std(wickets):.2f}\n"
    )

    file.write(
        f"Runs-Average Correlation: {runs_average_corr:.2f}\n"
    )

    file.write("\nTOP 10 OVERALL RUN SCORERS\n")

    top_runs = np.argsort(runs)[::-1][:10]

    for rank, index in enumerate(top_runs, start=1):

        file.write(
            f"{rank}. {player_names[index]} - "
            f"{runs[index]} runs\n"
        )

    file.write("\nTOP 10 WICKET TAKERS\n")

    top_wickets = np.argsort(wickets)[::-1][:10]

    for rank, index in enumerate(top_wickets, start=1):

        file.write(
            f"{rank}. {player_names[index]} - "
            f"{wickets[index]} wickets\n"
        )


print("\nStatistical Report Saved Successfully!")
print("Report Location:", REPORT_PATH)



