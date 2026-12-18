import pandas as pd
import os

HISTORY_FILE = "history.csv"


def save_history(study_hours, attendance, previous_marks,
                 assignments, sleep_hours, prediction):
    """
    Save prediction history to CSV file.
    """

    new_record = pd.DataFrame([{
        "Study Hours": study_hours,
        "Attendance": attendance,
        "Previous Marks": previous_marks,
        "Assignments": assignments,
        "Sleep Hours": sleep_hours,
        "Prediction": prediction
    }])

    if os.path.exists(HISTORY_FILE):
        history = pd.read_csv(HISTORY_FILE)
        history = pd.concat([history, new_record], ignore_index=True)
    else:
        history = new_record

    history.to_csv(HISTORY_FILE, index=False)


def load_history():
    """
    Load prediction history from CSV file.
    """

    if os.path.exists(HISTORY_FILE):
        return pd.read_csv(HISTORY_FILE)
    else:
        return pd.DataFrame(columns=[
            "Study Hours",
            "Attendance",
            "Previous Marks",
            "Assignments",
            "Sleep Hours",
            "Prediction"
        ])