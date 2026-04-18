# visuals.py
# Creates two matplotlib charts that open in a separate window
# These are called from the GUI buttons

from datetime import date, timedelta
from collections import Counter

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None


def _matplotlib_available():
    if plt is None:
        print("matplotlib not installed. Run: pip install matplotlib")
        return False
    return True


def show_weekly_chart(workouts):
    # Bar chart: calories burned each day for the last 7 days
    if not _matplotlib_available():
        return

    if not workouts:
        return

    today      = date.today()
    week_start = today - timedelta(days=6)
    days       = [(week_start + timedelta(days=i)) for i in range(7)]
    labels     = [d.strftime("%a\n%d %b") for d in days]

    cal_by_day = {str(d): 0.0 for d in days}
    for w in workouts:
        if w.date in cal_by_day:
            cal_by_day[w.date] += w.calories

    calories = [cal_by_day[str(d)] for d in days]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, calories, color="#0d7377", edgecolor="#1b3a6b", width=0.6)

    for bar, cal in zip(bars, calories):
        if cal > 0:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.5,
                f"{cal:.0f}", ha="center", va="bottom", fontsize=9
            )

    ax.set_title("Calories Burned - Last 7 Days", fontsize=14, fontweight="bold")
    ax.set_xlabel("Day")
    ax.set_ylabel("Calories (kcal)")
    ax.set_ylim(bottom=0)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()


def show_exercise_chart(workouts):
    # Horizontal bar chart: top 10 most logged exercises
    if not _matplotlib_available():
        return

    if not workouts:
        return

    counts = Counter(w.exercise for w in workouts)
    top10  = counts.most_common(10)

    if not top10:
        return

    names  = [e[0] for e in reversed(top10)]
    values = [e[1] for e in reversed(top10)]
    colours = ["#0d7377" if i % 2 == 0 else "#14a085" for i in range(len(names))]

    fig, ax = plt.subplots(figsize=(9, max(4, len(names) * 0.6)))
    bars = ax.barh(names, values, color=colours, edgecolor="#1b3a6b")

    for bar, val in zip(bars, values):
        ax.text(bar.get_width() + 0.1,
                bar.get_y() + bar.get_height() / 2,
                str(val), va="center", fontsize=9)

    ax.set_title("Top Exercises by Frequency", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of sessions")
    ax.xaxis.grid(True, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()