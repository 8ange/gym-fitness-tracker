# workouts.py
# This file has the four main workout features:
# add, view (sorted by date), search (linear search), delete

from datetime import date
from workout_class import Workout
from utils import get_int_input, get_float_input, print_header, clear_screen


def add_workout(workouts):
    # Ask the user to enter details for a new workout
    # Creates a Workout object and adds it to the list
    clear_screen()
    print_header("ADD WORKOUT")

    # Default date is today - user can press Enter to accept
    today = str(date.today())
    date_input = input(f"  Date (YYYY-MM-DD) [Enter = today {today}]: ").strip()

    if date_input == "":
        date_input = today
    else:
        try:
            date.fromisoformat(date_input)
        except ValueError:
            print("  Invalid date format, using today.")
            date_input = today

    exercise = input("  Exercise name: ").strip()
    if not exercise:
        print("  Exercise name cannot be empty. Using 'Unknown'.")
        exercise = "Unknown"

    # get_int_input and get_float_input now use loops (no recursion)
    sets      = get_int_input("  Number of sets: ", min_val=1, max_val=100)
    reps      = get_int_input("  Reps per set: ", min_val=1, max_val=200)
    weight_kg = get_float_input("  Weight in kg (0 for bodyweight): ", min_val=0, max_val=1000)

    # Simple calorie estimate: sets x reps x weight x 0.05
    # If bodyweight I use 10kg as a rough equivalent
    effective_weight = weight_kg if weight_kg > 0 else 10.0
    calories = round(sets * reps * effective_weight * 0.05, 1)

    # Create a new Workout object using the class
    new_workout = Workout(
        date      = date_input,
        exercise  = exercise.title(),
        sets      = sets,
        reps      = reps,
        weight_kg = weight_kg,
        calories  = calories,
    )

    workouts.append(new_workout)
    print(f"\n  Done! {new_workout.summary()}")

    return workouts


def view_all_workouts(workouts):
    # Display all workouts sorted by date - most recent first
    # I use Python's sorted() function with a lambda key as the sorting algorithm
    clear_screen()
    print_header("ALL WORKOUTS")

    if not workouts:
        print("  No workouts saved yet.")
        return

    # Sort by the date attribute of each Workout object, newest first
    sorted_workouts = sorted(workouts, key=lambda w: w.date, reverse=True)

    # Print a simple table with column headers
    print(f"  {'#':<4} {'Date':<12} {'Exercise':<20} {'Sets':<6} {'Reps':<6} {'kg':<8} {'kcal':<8}")
    print("  " + "-" * 68)

    for i, w in enumerate(sorted_workouts, start=1):
        print(
            f"  {i:<4} {w.date:<12} {w.exercise:<20} "
            f"{w.sets:<6} {w.reps:<6} {w.weight_kg:<8.1f} {w.calories:<8.1f}"
        )

    print(f"\n  Total: {len(workouts)} workouts")


def search_workout(workouts):
    # Search for workouts by exercise name using linear search
    # Linear search checks every single item in the list one by one - O(n)
    clear_screen()
    print_header("SEARCH WORKOUTS")

    if not workouts:
        print("  No workouts saved yet.")
        return

    query = input("  Enter exercise name to search: ").strip().lower()
    if not query:
        print("  No search term entered. Returning to menu.")
        return

    # Linear search - goes through every workout and checks if the name matches
    results = [w for w in workouts if query in w.exercise.lower()]

    if not results:
        print(f"  No results found for '{query}'.")
        return

    # Sort the results by date, newest first
    results = sorted(results, key=lambda w: w.date, reverse=True)

    print(f"\n  Found {len(results)} result(s) for '{query}':\n")
    print(f"  {'#':<4} {'Date':<12} {'Exercise':<20} {'Sets':<6} {'Reps':<6} {'kg':<8} {'kcal':<8}")
    print("  " + "-" * 68)

    total_cals = 0.0
    for i, w in enumerate(results, start=1):
        print(
            f"  {i:<4} {w.date:<12} {w.exercise:<20} "
            f"{w.sets:<6} {w.reps:<6} {w.weight_kg:<8.1f} {w.calories:<8.1f}"
        )
        total_cals += w.calories

    print(f"\n  Total calories for '{query}': {total_cals:.1f} kcal")


def delete_workout(workouts):
    # Show all workouts then let the user pick one to delete by number
    clear_screen()
    print_header("DELETE WORKOUT")

    if not workouts:
        print("  No workouts to delete.")
        return workouts

    view_all_workouts(workouts)

    # Build sorted list so the numbers match what the user sees
    sorted_workouts = sorted(workouts, key=lambda w: w.date, reverse=True)

    print()
    index = get_int_input("  Enter number to delete (0 to cancel): ",
                          min_val=0, max_val=len(sorted_workouts))

    if index == 0:
        print("  Cancelled.")
        return workouts

    # Find the object to delete from the sorted list
    to_delete = sorted_workouts[index - 1]

    # Remove by finding its index in the original list (safer than 'is')
    for i, w in enumerate(workouts):
        if (w.date == to_delete.date and w.exercise == to_delete.exercise and
            w.sets == to_delete.sets and w.reps == to_delete.reps and
            w.weight_kg == to_delete.weight_kg and w.calories == to_delete.calories):
            del workouts[i]
            print(f"  Deleted: {to_delete.exercise} on {to_delete.date}")
            break
    else:
        # Fallback in case of duplicate identical workouts (rare)
        print("  Warning: workout not found by content, removing by object reference.")
        workouts = [w for w in workouts if w is not to_delete]

    return workouts
