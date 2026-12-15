
import runpy
import sys
from pathlib import Path

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
MODULE_DIR = BASE_DIR / "scr"
DATASET_PATH = BASE_DIR / "dataset" / "players.csv"

MODULES = {
    "1": ("Generate Synthetic Dataset", "data_genration.py"),
    "2": ("NumPy Array Basics & Indexing", "array_creation.py"),
    "3": ("Data Processing & CSV Export", "data_processing.py"),
    "4": ("Individual Player Analysis", "player_analysis.py"),
    "5": ("Batting Performance Analysis", "batting_analysis.py"),
    "6": ("Bowling Performance Analysis", "bowling_analysis.py"),
    "7": ("Team-Wise Performance Analysis", "team_analysis.py"),
    "8": ("Overall Player Performance", "overall_analysis.py"),
    "9": ("Statistical Analysis", "statistical_analysis.py")
}


# ==========================================
# 2. CHECK PROJECT FILES
# ==========================================

def check_project_files():

    if not MODULE_DIR.exists():
        print("[ERROR] scr folder not found!")
        return False

    missing = []

    for title, filename in MODULES.values():

        if not (MODULE_DIR / filename).exists():
            missing.append(filename)

    if missing:

        print("\n[ERROR] Missing files:")

        for filename in missing:
            print("-", filename)

        return False

    print("\n[SUCCESS] All project modules found!")
    return True


# ==========================================
# 3. RUN INDIVIDUAL MODULE
# ==========================================

def run_script(filename):

    script_path = MODULE_DIR / filename

    if not script_path.exists():

        print("\n[ERROR] File not found:", filename)
        return

    # Generate dataset if missing
    if filename != "data_genration.py" and not DATASET_PATH.exists():

        print("\n[INFO] Dataset not found.")
        print("Generating dataset first...")

        run_script("data_genration.py")

        if not DATASET_PATH.exists():
            print("[ERROR] Dataset generation failed.")
            return

    print("\n" + "=" * 65)
    print("RUNNING:", filename)
    print("=" * 65)

    try:

        runpy.run_path(
            str(script_path),
            run_name="__main__"
        )

        print("\n" + "=" * 65)
        print("EXECUTION COMPLETED:", filename)
        print("=" * 65)

    except Exception as error:

        print("\n[ERROR] Module execution failed!")
        print("Reason:", error)


# ==========================================
# 4. COMPLETE PIPELINE
# ==========================================

def run_all_pipeline():

    print("\n" + "#" * 65)
    print("COMPLETE SPORTS PERFORMANCE ANALYSIS PIPELINE")
    print("#" * 65)

    successful = 0
    failed = []

    for key in sorted(MODULES, key=int):

        title, filename = MODULES[key]

        print("\nPHASE", key, "-", title)

        try:

            run_script(filename)

            if filename == "data_genration.py" and not DATASET_PATH.exists():
                failed.append(filename)
            else:
                successful += 1

        except Exception:
            failed.append(filename)

    print("\n" + "=" * 65)
    print("PIPELINE SUMMARY")
    print("=" * 65)

    print("Successful Modules:", successful)
    print("Failed Modules:", len(failed))

    if failed:
        print("Failed:", failed)
    else:
        print("ALL MODULES EXECUTED!")


# ==========================================
# 5. INTERACTIVE PLAYER / TEAM LOOKUP
# ==========================================

def interactive_lookup():

    if not DATASET_PATH.exists():

        print("\nDataset not found. Generating dataset...")

        run_script("data_genration.py")

        if not DATASET_PATH.exists():
            return

    print("\n========== INTERACTIVE LOOKUP ==========")
    print("1. Player Report")
    print("2. Team Report")

    choice = input("\nEnter your choice: ").strip()

    try:

        if choice == "1":

            player_name = input(
                "Enter Player Name (e.g. Player_025): "
            ).strip()

            namespace = runpy.run_path(
                str(MODULE_DIR / "overall_analysis.py"),
                run_name="lookup"
            )

            report = namespace.get("overall_player_report")

            if callable(report):
                report(player_name)
            else:
                print("[ERROR] Player report function not found.")

        elif choice == "2":

            team_name = input(
                "Enter Exact Team Name: "
            ).strip()

            namespace = runpy.run_path(
                str(MODULE_DIR / "team_analysis.py"),
                run_name="lookup"
            )

            report = namespace.get("team_summary")

            if callable(report):
                report(team_name)
            else:
                print("[ERROR] Team report function not found.")

        else:
            print("[WARNING] Invalid selection.")

    except Exception as error:
        print("[ERROR] Lookup failed:", error)


# ==========================================
# 6. DISPLAY MAIN MENU
# ==========================================

def display_menu():

    print("\n" + "=" * 65)
    print("       CRICKET SPORTS PERFORMANCE ANALYSIS")
    print("                    NUMPY PROJECT")
    print("=" * 65)

    for key, (title, filename) in MODULES.items():

        print(f"{key}. {title}")

    print("-" * 65)
    print("10. Complete End-to-End Pipeline")
    print("11. Interactive Player / Team Lookup")
    print(" 0. Exit")
    print("=" * 65)


# ==========================================
# 7. MAIN FUNCTION
# ==========================================

def main():

    if not check_project_files():
        return

    while True:

        display_menu()

        choice = input(
            "\nEnter your choice (0-11): "
        ).strip()

        if choice == "0":

            print("\nThank you for using Sports Performance Analysis!")
            print("Goodbye!")
            sys.exit(0)

        elif choice in MODULES:

            title, filename = MODULES[choice]

            print("\nSelected:", title)

            run_script(filename)

        elif choice == "10":

            run_all_pipeline()

        elif choice == "11":

            interactive_lookup()

        else:

            print("\n[WARNING] Please enter a valid option (0-11).")

        input("\nPress Enter to return to Main Menu...")


# ==========================================
# 8. PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
