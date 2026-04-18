# utils.py
# Shared helper functions used by all the other files
# Input validation uses loops (not recursion) to avoid RecursionError

import os


def clear_screen():
    # Clear the terminal - works on both Windows and Mac/Linux
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title):
    # Print a simple decorative header for each screen
    width = 50
    print()
    print("  " + "=" * width)
    print(f"  {'  ' + title:^{width}}")
    print("  " + "=" * width)
    print()


def pause():
    # Wait for the user to press Enter before continuing
    input("\n  Press Enter to continue...")


def get_int_input(prompt, min_val=None, max_val=None):
    # Ask the user for a whole number
    # Loop until valid input is given
    while True:
        try:
            value = int(input(f"  {prompt}"))

            if min_val is not None and value < min_val:
                print(f"  Must be at least {min_val}. Try again.")
                continue

            if max_val is not None and value > max_val:
                print(f"  Must be no more than {max_val}. Try again.")
                continue

            return value

        except ValueError:
            print("  Please enter a whole number.")


def get_float_input(prompt, min_val=None, max_val=None):
    # Same as get_int_input but for decimal numbers like 75.5
    # Loop until valid input is given
    while True:
        try:
            value = float(input(f"  {prompt}"))

            if min_val is not None and value < min_val:
                print(f"  Must be at least {min_val}. Try again.")
                continue

            if max_val is not None and value > max_val:
                print(f"  Must be no more than {max_val}. Try again.")
                continue

            return value

        except ValueError:
            print("  Please enter a number (e.g. 60 or 75.5).")
