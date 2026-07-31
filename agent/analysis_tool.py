def analyze_student(student_data):
    """
    Analyzes the student's profile and returns feedback.
    """

    analysis = []

    if student_data["cgpa"] >= 8.5:
        analysis.append("✅ Excellent CGPA")

    elif student_data["cgpa"] >= 7:
        analysis.append("🟡 Good CGPA")

    else:
        analysis.append("❌ Improve your CGPA")

    return analysis