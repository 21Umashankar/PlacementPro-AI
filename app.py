from flask import Flask, render_template, request
from agent.prediction_tool import predict_placement
from agent.career_mentor import career_guidance

app = Flask(__name__)

SECTION_ORDER = [
    "Recommended Career",
    "Reason",
    "Skill Gaps",
    "Learning Roadmap",
    "Project Ideas",
    "Recommended Certifications",
    "Interview Preparation",
]

SECTION_ICONS = {
    "Recommended Career": "bi bi-person-workspace",
    "Reason": "bi bi-lightbulb",
    "Skill Gaps": "bi bi-tools",
    "Learning Roadmap": "bi bi-map",
    "Project Ideas": "bi bi-journal-code",
    "Recommended Certifications": "bi bi-award",
    "Interview Preparation": "bi bi-chat-square-text",
}


def parse_analysis_sections(analysis_text):
    sections = {title: [] for title in SECTION_ORDER}
    current_heading = None

    for raw_line in analysis_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        heading_match = None
        for title in SECTION_ORDER:
            if line.lower() == f"## {title.lower()}:" or line.lower() == f"{title.lower()}:":
                heading_match = title
                break

        if heading_match:
            current_heading = heading_match
            continue

        if current_heading:
            cleaned = line.lstrip("•- ").strip()
            if cleaned:
                if cleaned.startswith("##"):
                    continue
                cleaned = cleaned.lstrip("*- ").strip()
                if cleaned:
                    sections[current_heading].append(cleaned)

    return [(title, sections[title]) for title in SECTION_ORDER if sections[title]]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    student_data = {
        "cgpa": float(request.form["cgpa"]),
        "communication": float(request.form["communication"]),
        "coding": float(request.form["coding"]),
        "projects": int(request.form["projects"]),
        "internships": int(request.form["internships"]),
        "certifications": int(request.form["certifications"]),
        "attendance": float(request.form["attendance"]),
        "backlogs": int(request.form["backlogs"])
    }

    if not (0 <= student_data["cgpa"] <= 10):
        return "Invalid CGPA"

    if not (1 <= student_data["communication"] <= 10):
        return "Invalid Communication Skills"

    if not (1 <= student_data["coding"] <= 10):
        return "Invalid Coding Skills"

    if not (0 <= student_data["attendance"] <= 100):
        return "Invalid Attendance"

    if student_data["projects"] < 0:
        return "Projects cannot be negative"

    if student_data["internships"] < 0:
        return "Internships cannot be negative"

    if student_data["certifications"] < 0:
        return "Certifications cannot be negative"

    if student_data["backlogs"] < 0:
        return "Backlogs cannot be negative"

    result, percentage = predict_placement(student_data)
    analysis = career_guidance(
        student_data,
        result,
        percentage
    )
    analysis_sections = parse_analysis_sections(analysis)

    return render_template(
        "result.html",
        prediction=result,
        percentage=percentage,
        analysis=analysis,
        analysis_sections=analysis_sections,
        section_icons=SECTION_ICONS,
        student_data=type("StudentData", (), student_data)()
    )

if __name__ == "__main__":
    app.run(debug=True)