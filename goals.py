# goals.py
# This file handles setting a weekly calorie goal and checking progress
# The goal is saved to a JSON file so it stays between sessions

import json
import os
from datetime import date, timedelta
from utils import get_float_input, print_header, clear_screen

GOAL_FILE = os.path.join(os.path.dirname(__file__), "goal.json")


def _load_goal():
    # Read the saved goal from the JSON file
    # Returns 0.0 if no goal has been set yet
    if not os.path.exists(GOAL_FILE):
        return 0.0
    try:
        with open(GOAL_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return float(data.get("weekly_calories", 0.0))
    except (json.JSONDecodeError, ValueError, IOError):
        return 0.0


def _save_goal(goal_value):
    # Write the goal to a JSON file as a dictionary
    try:
        with open(GOAL_FILE, "w", encoding="utf-8") as f:
            json.dump({"weekly_calories": goal_value}, f)
    except IOError as e:
        print(f"\n  Error saving goal: {e}")


def set_goal():
    # Let the user set a new weekly calorie target
    clear_screen()
    print_header("SET WEEKLY GOAL")

    current = _load_goal()
    if current > 0:
        print(f"  Current goal: {current:.1f} kcal/week")
    else:
        print("  No goal set yet.")

    print()
    new_goal = get_float_input("  Enter new weekly calorie goal (kcal): ", min_val=1, max_val=100000)
    _save_goal(new_goal)
    print(f"\n  Goal set to {new_goal:.1f} kcal/week!")
    input("\n  Press Enter to continue...")


def check_goal(workouts):
    # Compare this week's total calories against the saved goal
    # This week = today and the 6 days before it
    clear_screen()
    print_header("GOAL PROGRESS")

    goal = _load_goal()
    if goal <= 0:
        print("  No goal set. Use option 5 to set one first.")
        return

    today      = date.today()
    week_start = today - timedelta(days=6)

    # Loop through all workouts and add up calories from this week
    week_cals  = 0.0
    week_count = 0

    for w in workouts:
        try:
            workout_date = date.fromisoformat(w.date)
        except ValueError:
            continue
        if week_start <= workout_date <= today:
            week_cals  += w.calories
            week_count += 1

    percentage = (week_cals / goal * 100) if goal > 0 else 0
    remaining  = max(0.0, goal - week_cals)

    print(f"  Period:    {week_start}  to  {today}")
    print(f"  Workouts:  {week_count}")
    print(f"  Calories:  {week_cals:.1f} / {goal:.1f} kcal")
    print(f"  Progress:  {percentage:.1f}%")

    # Simple ASCII progress bar - each filled block = 5%
    filled = int(percentage / 5)
    bar    = "█" * min(filled, 20) + "░" * (20 - min(filled, 20))
    print(f"\n  [{bar}] {percentage:.0f}%")

    if week_cals >= goal:
        print("\n  Goal reached! Well done!")
    else:
        print(f"\n  {remaining:.1f} kcal still needed to reach your goal.")
