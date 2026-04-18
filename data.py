# data.py
# This file handles loading and saving workout data to a CSV file
# I use Python's built-in csv module - no pip install needed
# Workouts are saved as Workout objects using the Workout class

import csv
import os
from workout_class import Workout

# The CSV file is saved in the same folder as the scripts
DATA_FILE = os.path.join(os.path.dirname(__file__), "workouts.csv")

# These are the column names used in the CSV file
HEADERS = ["date", "exercise", "sets", "reps", "weight_kg", "calories"]


def load_workouts():
    # Read all saved workouts from the CSV file
    # Returns a list of Workout objects
    # If the file does not exist yet, returns an empty list
    # Skips corrupted rows instead of failing entirely
    workouts = []

    if not os.path.exists(DATA_FILE):
        return workouts

    try:
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row_num, row in enumerate(reader, start=2):  # row 1 = headers
                try:
                    workout = Workout.from_dict(row)
                    workouts.append(workout)
                except (KeyError, ValueError) as e:
                    print(f"\n  Warning: skipping row {row_num} in CSV: {e}")
    except (FileNotFoundError, IOError) as e:
        print(f"\n  Warning: could not open data file ({e}). Starting fresh.")
        workouts = []

    return workouts


def save_workouts(workouts):
    # Save all Workout objects to the CSV file
    # I convert each Workout object to a dictionary using to_dict()
    # then write it with csv.DictWriter
    try:
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=HEADERS)
            writer.writeheader()
            for workout in workouts:
                writer.writerow(workout.to_dict())
    except IOError as e:
        print(f"\n  Error: could not save data ({e}).")