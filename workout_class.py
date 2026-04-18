# workout_class.py
# I created a Workout class to represent one workout entry as an object
# Instead of using a plain dictionary everywhere, each workout is a Workout object
# This is OOP - Object Oriented Programming

class Workout:
    def __init__(self, date, exercise, sets, reps, weight_kg, calories):
        # __init__ runs automatically when I create a new Workout object
        # self refers to this specific object
        self.date      = date
        self.exercise  = exercise
        self.sets      = sets
        self.reps      = reps
        self.weight_kg = weight_kg
        self.calories  = calories

    def summary(self):
        # This method returns a short one-line description of the workout
        return (f"{self.date} | {self.exercise} | "
                f"{self.sets}x{self.reps} | {self.weight_kg}kg | "
                f"{self.calories} kcal")

    def to_dict(self):
        # Converts the Workout object into a dictionary
        # I need this to save the workout to a CSV file
        return {
            "date":      self.date,
            "exercise":  self.exercise,
            "sets":      self.sets,
            "reps":      self.reps,
            "weight_kg": self.weight_kg,
            "calories":  self.calories,
        }

    @staticmethod
    def from_dict(data):
        # Creates a Workout object from a dictionary
        # I use this when loading saved workouts from the CSV file
        return Workout(
            date      = data["date"],
            exercise  = data["exercise"],
            sets      = int(data["sets"]),
            reps      = int(data["reps"]),
            weight_kg = float(data["weight_kg"]),
            calories  = float(data["calories"]),
        )
