from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import mysql.connector

from predict import predict_result

app = FastAPI(
    title="Student Result Prediction API",
    version="1.0"
)

# -------------------------------
# Enable CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Database Connection
# -------------------------------
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="student_prediction"
    )

    cursor = db.cursor()

except Exception as e:
    print("Database Connection Error:", e)


# -------------------------------
# Input Model
# -------------------------------
class Student(BaseModel):
    study_hours: float
    attendance: float
    internal_marks: float
    assignment_score: float


# -------------------------------
# Home Route
# -------------------------------
@app.get("/")
def home():
    return {
        "message": "Student Result Prediction API Running Successfully"
    }


# -------------------------------
# Prediction Route
# -------------------------------
@app.post("/predict")
def predict(student: Student):

    try:

        prediction = predict_result(
            student.study_hours,
            student.attendance,
            student.internal_marks,
            student.assignment_score
        )

        sql = """
        INSERT INTO prediction_history
        (
        study_hours,
        attendance,
        internal_marks,
        assignment_score,
        prediction
        )
        VALUES(%s,%s,%s,%s,%s)
        """

        values = (
            student.study_hours,
            student.attendance,
            student.internal_marks,
            student.assignment_score,
            prediction
        )

        cursor.execute(sql, values)
        db.commit()

        return {
            "prediction": prediction
        }

    except Exception as e:

        raise HTTPException(status_code=500, detail=str(e))


# -------------------------------
# View Prediction History
# -------------------------------
@app.get("/history")
def history():

    cursor.execute(
        "SELECT * FROM prediction_history ORDER BY id DESC"
    )

    rows = cursor.fetchall()

    history = []

    for row in rows:

        history.append({

            "id": row[0],
            "study_hours": row[1],
            "attendance": row[2],
            "internal_marks": row[3],
            "assignment_score": row[4],
            "prediction": row[5]

        })

    return history


# -------------------------------
# Delete History
# -------------------------------
@app.delete("/delete/{id}")
def delete_prediction(id: int):

    cursor.execute(
        "DELETE FROM prediction_history WHERE id=%s",
        (id,)
    )

    db.commit()

    return {
        "message": "Prediction Deleted Successfully"
    }


# -------------------------------
# Total Predictions
# -------------------------------
@app.get("/total")
def total_predictions():

    cursor.execute(
        "SELECT COUNT(*) FROM prediction_history"
    )

    total = cursor.fetchone()[0]

    return {
        "Total Predictions": total
    }


# -------------------------------
# API Status
# -------------------------------
@app.get("/status")
def status():
    

    return {
        "API": "Running",
        "Machine Learning": "Loaded",
        "Database": "Connected"
    }