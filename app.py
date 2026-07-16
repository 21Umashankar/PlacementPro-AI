from flask import Flask, render_template, request
import joblib
import pandas as pd

# Create Flask app
app = Flask(__name__)

# Load the trained ML model
model = joblib.load("model.pkl")


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction Route
@app.route("/predict", methods=["POST"])
def predict():

    # Get values from the form
    cgpa = float(request.form["cgpa"])
    communication = float(request.form["communication"])
    coding = float(request.form["coding"])
    projects = int(request.form["projects"])
    internships = int(request.form["internships"])
    certifications = int(request.form["certifications"])
    attendance = float(request.form["attendance"])
    backlogs = int(request.form["backlogs"])

    # Validation
    if not (0 <= cgpa <= 10):
        return "Invalid CGPA"

    if not (1 <= communication <= 10):
        return "Invalid Communication Skills"

    if not (1 <= coding <= 10):
        return "Invalid Coding Skills"

    if not (0 <= attendance <= 100):
        return "Invalid Attendance"

    if projects < 0:
        return "Projects cannot be negative"

    if internships < 0:
        return "Internships cannot be negative"

    if certifications < 0:
        return "Certifications cannot be negative"

    if backlogs < 0:
        return "Backlogs cannot be negative"
    
    # Create a DataFrame with the same feature names used during training
    features = pd.DataFrame({
        "CGPA": [cgpa],
        "Communication_Skills": [communication],
        "Coding_Skills": [coding],
        "Projects": [projects],
        "Internships": [internships],
        "Certifications": [certifications],
        "Attendance": [attendance],
        "Backlogs": [backlogs]
    })

    # Make prediction
    prediction = model.predict(features)[0]
    # Predict placement
    probability = model.predict_proba(features)

    placement_probability = probability[0][1] * 100
      
    if prediction == 1:
        result = "🎉 Likely to be Placed"
    else:
        result = "❌ Not Likely to be Placed"

    return render_template(
        "index.html",
        prediction=result,
        percentage=round(placement_probability, 2)
    )


# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)