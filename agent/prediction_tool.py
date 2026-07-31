import joblib
import pandas as pd

# Load the trained ML model
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "ml", "model.pkl")

model = joblib.load(MODEL_PATH)


def predict_placement(student_data):
    """
    Predicts the placement result and probability
    using the trained ML model.
    """

    # Create DataFrame
    features = pd.DataFrame([{
    "CGPA": student_data["cgpa"],
    "Communication": student_data["communication"],
    "Coding": student_data["coding"],
    "Projects": student_data["projects"],
    "Internships": student_data["internships"],
    "Certifications": student_data["certifications"],
    "Attendance": student_data["attendance"],
    "Backlogs": student_data["backlogs"]
}])

    # Make prediction
    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)

    placement_probability = probability[0][1] * 100

    if prediction == 1:
        result = "🎉 Likely to be Placed"
    else:
        result = "❌ Not Likely to be Placed"

    return result, round(placement_probability, 2)