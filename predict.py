import joblib
import numpy as np

# Load the trained model and scaler
model = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")


def predict_result(study_hours, attendance, previous_marks, assignments, sleep_hours):
    # Create input array
    input_data = np.array([[study_hours,
                            attendance,
                            previous_marks,
                            assignments,
                            sleep_hours]])

    # Scale the input
    input_scaled = scaler.transform(input_data)

    # Predict
    prediction = model.predict(input_scaled)[0]

    # Return result
    if prediction == 1:
        return "PASS"
    else:
        return "FAIL"