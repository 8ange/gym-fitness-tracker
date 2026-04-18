# gui.py
# Main GUI window for the Gym and Fitness Tracker.

import tkinter as tk
from datetime import date, timedelta
from workout_class import Workout
from data import load_workouts, save_workouts
from goals import _load_goal, _save_goal
from visuals import show_weekly_chart, show_exercise_chart
from weather_tip import get_weather_tip


# COLOURS
# S5.3 (p.10): Colors - most Tkinter attributes that represent colors
# can be set either to a web-style hex color specifier or to a locally defined
# color name
BG      = "#F7F3EE"  # warm off-white / main background
CARD    = "#FFFFFF"  # white / card sections
ACCENT  = "#5C8374"  # muted green / buttons and highlights
ACCENT2 = "#9EC8B9"  # lighter green / subtitle text
DARK    = "#1B2A2A"  # near-black / main text
MID     = "#6B7B7B"  # grey / smaller helper text
DANGER  = "#C0392B"  # red / error messages
HEAD_BG = "#1B2A2A"  # dark background / the header
HEAD_FG = "#F7F3EE"  # cream text on the dark header


# FONTS
# S5.4 (p.10): You can specify a font as a tuple (family, size, style)
# where style can be "bold", "italic" or "bold italic"
FONT_TITLE = ("Georgia",     20, "bold")   # app title in header
FONT_SUB   = ("Georgia",     11)           # subtitle under header
FONT_LABEL = ("Helvetica",   10, "bold")   # section headings and field names
FONT_ENTRY = ("Helvetica",   11)           # text the user types into fields
FONT_SMALL = ("Helvetica",    9)           # small helper or status text
FONT_MONO  = ("Courier New", 10)           # workout list (monospace so columns line up)
FONT_BTN   = ("Helvetica",   10, "bold")   # button labels


def run_app():
    #Creates and runs the main application window.
    #Based on S2 (p.4): create root window, build widgets, call mainloop().


    # Load saved workouts from the CSV file when the app starts
    workouts = load_workouts()

    # ROOT WINDOW
    # S2 (p.4): "tk.Tk() creates the root window"
    # "app.mainloop() starts the application's main loop,
    #  waiting for mouse and keyboard events"
    window = tk.Tk()
    window.title("Gym & Fitness Tracker")
    window.geometry("520x800")   # width x height in pixels
    window.configure(bg=BG)
    window.resizable(False, False)

    # HEADER
    # S11 (p.47): Frame widget "is a container for other widgets"
    # Label widgets inside a dark Frame to make the header bar
    header_frame = tk.Frame(window, bg=HEAD_BG, pady=22)
    header_frame.grid(row=0, column=0, sticky="ew")
    window.grid_columnconfigure(0, weight=1)

    # S12 (p.48): Label widget - "display one or more lines of text"
    # text= sets the text, bg= and fg= set background/foreground colour
    tk.Label(
        header_frame,
        text="Gym and Fitness Tracker",
        font=FONT_TITLE,
        bg=HEAD_BG,
        fg=HEAD_FG
    ).pack()

    # S12 (p.48): another Label for the subtitle
    tk.Label(
        header_frame,
        text="Your personal workout diary",
        font=FONT_SUB,
        bg=HEAD_BG,
        fg=ACCENT2
    ).pack()

    # WEATHER TIP
    # S52 (p.153): StringVar is a "control variable the value
    # behind the widget". When I call weather_var.set("some text"),
    # the Label updates automatically because textvariable=weather_var
    weather_var = tk.StringVar()
    weather_var.set("")

    # S12 (p.48): Label with textvariable= so it updates automatically
    # wraplength= limits line width before text wraps (from Label options table)
    tk.Label(
        window,
        textvariable=weather_var,
        font=("Helvetica", 9, "italic"),
        bg=BG,
        fg=MID,
        wraplength=460,
        pady=6
    ).grid(row=1, column=0, sticky="ew", padx=30)

    def load_weather():
        # Fetch the weather tip and put it into the StringVar
        # The Label will update automatically because textvariable=weather_var
        import io, sys
        buf = io.StringIO()
        sys.stdout = buf
        get_weather_tip()
        sys.stdout = sys.__stdout__
        weather_var.set(buf.getvalue().strip())

    # S26 (p.97): .after(ms, function) "Arranges for function to be
    # called after delay milliseconds"
    # I use 600ms so the window opens first before the API call happens
    window.after(600, load_weather)

    # ADD WORKOUT SECTION
    # S13 (p.50): LabelFrame widget - "like the Frame widget, but
    # allows you to display a label as part of the border around the area"
    # I use it to create a labelled box for the input form
    add_frame = tk.LabelFrame(
        window,
        text=" Log a Workout ",
        font=FONT_LABEL,
        bg=CARD,
        fg=ACCENT,
        padx=15,
        pady=12,
        # S5.6 (p.12): relief=tk.GROOVE draws a grooved border
        relief=tk.GROOVE,
        bd=2
    )
    add_frame.grid(row=2, column=0, sticky="ew", padx=30, pady=(8, 4))
    add_frame.grid_columnconfigure(1, weight=1)

    def make_label_entry(parent, label_text, row_num):
        """
        Creates one Label + Entry pair in the form.
        S12 (p.48): Label widget for the field name.
        S10 (p.41): Entry widget for user input.
        S4.1 (p.6): .grid(row=, column=, sticky=) places each widget
        in the correct cell of the grid.
        """
        # S12 (p.48): Label for the field name
        tk.Label(
            parent,
            text=label_text,
            font=FONT_LABEL,
            bg=CARD,
            fg=DARK,
            anchor="w"
        ).grid(row=row_num, column=0, sticky="w", pady=5, padx=(0, 10))

        # S10 (p.41): Entry widget
        # "The purpose of an Entry widget is to let the user see and
        #  modify a single line of text"
        # bg= sets the background colour inside the entry area
        # insertbackground= sets the colour of the blinking cursor inside
        entry = tk.Entry(
            parent,
            font=FONT_ENTRY,
            width=22,
            bg="#F0EDE8",
            fg=DARK,
            insertbackground=DARK,
            # S5.6 (p.12): relief=tk.FLAT removes the 3D border
            relief=tk.FLAT,
            bd=4
        )
        entry.grid(row=row_num, column=1, sticky="ew", pady=5)
        return entry

    # Create all four input fields
    # Create all five input fields - added date field back
    # Pre-fill date with today so user doesn't have to type it every time
    # S10 (p.41): .insert(0, text) adds text at position 0 in the Entry
    e_date = make_label_entry(add_frame, "Date (DD-MM-YYYY)", 1)
    e_date.insert(0, date.today().strftime("%d-%m-%Y"))
    e_exercise = make_label_entry(add_frame, "Exercise", 2)
    e_sets = make_label_entry(add_frame, "Sets", 3)
    e_reps = make_label_entry(add_frame, "Reps per set", 4)
    e_weight = make_label_entry(add_frame, "Weight (kg)", 5)

    # S52 (p.153): StringVar for the status message below the button
    status_var = tk.StringVar()

    # S12 (p.48): Label that shows error or success messages
    tk.Label(
        add_frame,
        textvariable=status_var,
        font=FONT_SMALL,
        bg=CARD,
        fg=DANGER,
        height=1
    ).grid(row=7, column=0, columnspan=2)

    def add_workout_clicked():
        """
        Called when the user clicks the ADD WORKOUT button.
        S10 (p.41): .get() "Returns the entry's current text as a string"
        S10 (p.44): .delete(first, last) "Deletes characters from the widget"
        """
        # S10 (p.41): .get() reads the current text from each Entry
        exercise = e_exercise.get().strip().title()
        if not exercise:
            status_var.set("Please enter an exercise name.")
            return

        # Validate number fields with try/except
        # If the user types letters, int() raises ValueError - we catch it
        try:
            sets   = int(e_sets.get().strip())
            reps   = int(e_reps.get().strip())
            weight = float(e_weight.get().strip())
        except ValueError:
            status_var.set("Sets and reps: whole numbers. Weight: a number.")
            return

        if sets < 1 or reps < 1 or weight < 0:
            status_var.set("All values must be positive numbers.")
            return

        # Estimate calories: sets x reps x weight x 0.05
        eff_weight = weight if weight > 0 else 10.0
        calories   = round(sets * reps * eff_weight * 0.05, 1)

        # Save the new workout using the Workout class
        date_val = e_date.get().strip()
        try:
            # convert from DD-MM-YYYY to YYYY-MM-DD for saving
            from datetime import datetime
            parsed = datetime.strptime(date_val, "%d-%m-%Y")
            date_iso = parsed.strftime("%Y-%m-%d")
        except ValueError:
            status_var.set("Invalid date. Use DD-MM-YYYY format, e.g. 18-04-2026")
            return

        new_workout = Workout(
            date_iso, exercise, sets, reps, weight, calories
        )

        workouts.append(new_workout)
        save_workouts(workouts)
        status_var.set(f"Saved — {exercise}, ~{calories} kcal burned")

        # S10 (p.44): .delete(0, tk.END) clears the entire Entry
        # "tk.END refers to the position after the existing text"
        for entry in (e_exercise, e_sets, e_reps, e_weight):
            entry.delete(0, tk.END)
        e_date.delete(0, tk.END)
        e_date.insert(0, date.today().strftime("%d-%m-%Y"))

        # Refresh the workout list and progress bar
        refresh_list()
        show_progress()

    # S7 (p.18): Button widget
    # "w = tk.Button(parent, option=value, ...)"
    # command= is "the function or method to be called when the button is clicked"
    # S5.8 (p.13): cursor="hand2" changes mouse cursor on hover
    # S5.6 (p.12): relief=tk.FLAT removes the default raised border
    add_btn = tk.Button(
        add_frame,
        text="＋  Add Workout",
        font=FONT_BTN,
        bg=ACCENT,
        fg="white",
        activebackground=ACCENT2,  # colour shown when button is being clicked
        activeforeground=DARK,
        relief=tk.FLAT,
        bd=0,
        padx=12,
        pady=8,
        cursor="hand2",            # Section 5.8 (p.13): cursor option
        command=add_workout_clicked
    )
    add_btn.grid(row=6, column=0, columnspan=2, pady=(12, 4), sticky="ew")

    # RECENT SESSIONS
    # S13 (p.50): LabelFrame for the workout list section
    list_frame = tk.LabelFrame(
        window,
        text=" Recent Sessions ",
        font=FONT_LABEL,
        bg=CARD,
        fg=ACCENT,
        padx=10,
        pady=8,
        relief=tk.GROOVE,
        bd=2
    )
    list_frame.grid(row=3, column=0, sticky="ew", padx=30, pady=4)
    list_frame.grid_columnconfigure(0, weight=1)

    # S24 (p.82): Text widget
    # "The Text widget is much more powerful than the Label widget"
    # "It can display multiple lines of text"
    # state=tk.DISABLED makes it read-only - the user can read but not edit
    workout_text = tk.Text(
        list_frame,
        height=7,
        font=FONT_MONO,
        bg="#F8F6F2",
        fg=DARK,
        state=tk.DISABLED,   # read-only: the user cannot type in here
        relief=tk.FLAT,
        bd=0,
        padx=5,
        pady=5
    )
    workout_text.grid(row=0, column=0, sticky="ew")

    def refresh_list():
        """
        Updates the Text widget with the current list of workouts.
        Section 24.8 (p.88): Text widget methods:
          .configure(state=tk.NORMAL)  - enable editing so we can update it
          .delete("1.0", tk.END)       - clear all existing content
          .insert(tk.END, text)        - add new text at the end
          .configure(state=tk.DISABLED)- make read-only again
        "1.0" means line 1, character 0 - the very beginning of the text
        """
        # Sort workouts by date - most recent first
        sorted_workouts = sorted(workouts, key=lambda w: w.date, reverse=True)

        # Must set to NORMAL before we can write to it
        workout_text.configure(state=tk.NORMAL)
        # Delete everything from start ("1.0") to end (tk.END)
        workout_text.delete("1.0", tk.END)

        if not sorted_workouts:
            workout_text.insert(tk.END, "  No workouts yet. Add your first one above!")
        else:
            # Print column headers
            header = f"{'Date':<12}{'Exercise':<16}{'Sets':<5}{'kg':<7}{'kcal'}\n"
            workout_text.insert(tk.END, header)
            workout_text.insert(tk.END, "─" * 48 + "\n")
            for w in sorted_workouts:
                line = (f"{w.date:<12}{w.exercise:<16}"
                        f"{w.sets:<5}{w.weight_kg:<7.1f}{w.calories}\n")
                workout_text.insert(tk.END, line)

        # Set back to DISABLED so the user cannot edit the list
        workout_text.configure(state=tk.DISABLED)

    refresh_list()

    # WEEKLY GOAL
    # S13 (p.50): LabelFrame for the goal section
    goal_frame = tk.LabelFrame(
        window,
        text=" Weekly Calorie Goal ",
        font=FONT_LABEL,
        bg=CARD,
        fg=ACCENT,
        padx=15,
        pady=10,
        relief=tk.GROOVE,
        bd=2
    )
    goal_frame.grid(row=4, column=0, sticky="ew", padx=30, pady=4)
    goal_frame.grid_columnconfigure(1, weight=1)

    # S12 (p.48): Label for the field name
    tk.Label(
        goal_frame,
        text="Target (kcal per week):",
        font=FONT_SMALL,
        bg=CARD,
        fg=MID
    ).grid(row=0, column=0, sticky="w")

    # S10 (p.41): Entry widget for the goal number
    goal_entry = tk.Entry(
        goal_frame,
        font=FONT_ENTRY,
        width=8,
        bg="#F0EDE8",
        fg=DARK,
        insertbackground=DARK,
        relief=tk.FLAT,
        bd=4
    )
    # Pre-fill with the saved goal if one exists
    saved = _load_goal()
    if saved > 0:
        goal_entry.insert(0, str(int(saved)))
    goal_entry.grid(row=0, column=1, sticky="w", padx=8)

    def save_goal_clicked():
        """
        Saves the weekly calorie goal when the button is clicked.
        Section 10 (p.41): .get() reads the current value from the Entry.
        """
        try:
            val = float(goal_entry.get().strip())
            if val <= 0:
                raise ValueError
            _save_goal(val)
            show_progress()
        except ValueError:
            pass  # silently ignore invalid input

    # S7 (p.18): Button to save the goal
    tk.Button(
        goal_frame,
        text="Save Goal",
        font=FONT_BTN,
        bg=ACCENT,
        fg="white",
        activebackground=ACCENT2,
        activeforeground=DARK,
        relief=tk.FLAT,
        bd=0,
        padx=8,
        pady=4,
        cursor="hand2",
        command=save_goal_clicked
    ).grid(row=0, column=2, padx=(6, 0))

    # S52 (p.153): Two StringVars for the progress bar display
    # Linked to Labels via textvariable= so they update automatically
    bar_var   = tk.StringVar()
    label_var = tk.StringVar()

    # S12 (p.48): Labels connected to the StringVars
    tk.Label(
        goal_frame,
        textvariable=bar_var,
        font=("Courier New", 11, "bold"),
        bg=CARD,
        fg=DARK
    ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(8, 0))

    tk.Label(
        goal_frame,
        textvariable=label_var,
        font=FONT_SMALL,
        bg=CARD,
        fg=MID
    ).grid(row=2, column=0, columnspan=3, sticky="w")

    def show_progress():
        """
        Calculates this week's calories and updates the progress bar.
        Uses StringVar.set() to update the Labels automatically.
        S52 (p.153): "You can retrieve the text using v.get(),
        or set it using v.set(), where v is the associated control variable"
        """
        goal = _load_goal()
        if goal <= 0:
            bar_var.set("Set a goal above to track your weekly progress.")
            label_var.set("")
            return

        today    = date.today()
        wk_start = today - timedelta(days=6)
        week_cal = 0.0

        for w in workouts:
            try:
                wd = date.fromisoformat(w.date)
                if wk_start <= wd <= today:
                    week_cal += w.calories
            except ValueError:
                continue

        pct    = min(week_cal / goal * 100, 100)
        filled = int(pct / 5)
        bar    = "█" * filled + "░" * (20 - filled)

        # S52 (p.153): .set() updates the StringVar and the Label refreshes
        bar_var.set(f"{bar}  {pct:.0f}%")

        if pct >= 100:
            label_var.set(f"{week_cal:.0f} / {goal:.0f} kcal  —  ★ Goal reached!")
        else:
            label_var.set(
                f"{week_cal:.0f} / {goal:.0f} kcal  —  "
                f"{goal - week_cal:.0f} kcal still to go"
            )

    show_progress()

    # CHART BUTTONS
    # S11 (p.47): Frame widget to hold the two buttons side by side
    # "Your application's root window is basically a frame"
    # "Frame widgets are a valuable tool in making your application modular"
    btn_frame = tk.Frame(window, bg=BG)
    btn_frame.grid(row=5, column=0, pady=12)

    # S7 (p.18): Two Button widgets for the charts
    # command= links each button to the correct chart function
    # padx= and pady= add space inside the button around the text
    tk.Button(
        btn_frame,
        text="Weekly Chart",
        font=FONT_BTN,
        bg=ACCENT,
        fg="white",
        activebackground=ACCENT2,
        activeforeground=DARK,
        relief=tk.FLAT,
        bd=0,
        padx=14,
        pady=8,
        width=16,
        cursor="hand2",
        command=lambda: show_weekly_chart(workouts)
    ).grid(row=0, column=0, padx=8)

    tk.Button(
        btn_frame,
        text="Top Exercises",
        font=FONT_BTN,
        bg=ACCENT,
        fg="white",
        activebackground=ACCENT2,
        activeforeground=DARK,
        relief=tk.FLAT,
        bd=0,
        padx=14,
        pady=8,
        width=16,
        cursor="hand2",
        command=lambda: show_exercise_chart(workouts)
    ).grid(row=0, column=1, padx=8)

    # S11 (p.47): thin Frame used as a decorative bottom stripe
    tk.Frame(window, bg=ACCENT, height=4).grid(
        row=6, column=0, sticky="ew"
    )

    # S2 (p.4): mainloop() starts the event loop
    # "Starts the application's main loop, waiting for mouse and keyboard events"
    # Without this the window would open and immediately close
    window.mainloop()