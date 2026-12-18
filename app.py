from flask import Flask, render_template, request
import pandas as pd
import os
from predict import predict_result

app = Flask(__name__)

HISTORY_FILE = "history.csv"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    study_hours = float(request.form["study_hours"])
    attendance = float(request.form["attendance"])
    previous_marks = float(request.form["previous_marks"])
    assignments = int(request.form["assignments"])
    sleep_hours = float(request.form["sleep_hours"])

    result = predict_result(
        study_hours,
        attendance,
        previous_marks,
        assignments,
        sleep_hours
    )

    new_data = pd.DataFrame([{
        "Study Hours": study_hours,
        "Attendance": attendance,
        "Previous Marks": previous_marks,
        "Assignments": assignments,
        "Sleep Hours": sleep_hours,
        "Prediction": result
    }])

    if os.path.exists(HISTORY_FILE):
        history = pd.read_csv(HISTORY_FILE)
        history = pd.concat([history, new_data], ignore_index=True)
    else:
        history = new_data

    history.to_csv(HISTORY_FILE, index=False)

    return render_template(
        "prediction.html",
        prediction=result,
        study_hours=study_hours,
        attendance=attendance,
        previous_marks=previous_marks,
        assignments=assignments,
        sleep_hours=sleep_hours
    )


@app.route("/history")
def history():
    if os.path.exists(HISTORY_FILE):
        data = pd.read_csv(HISTORY_FILE)
        records = data.to_dict(orient="records")
    else:
        records = []

    return render_template("history.html", records=records)


if __name__ == "__main__":
    app.run(debug=True)