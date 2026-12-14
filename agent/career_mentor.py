import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def career_guidance(profile,prediction,probability):

    prompt = f"""
You are PlacementPro AI, an experienced AI Career Mentor.

The following is the profile of a student using your platform.

Student Profile:
{profile}

Placement Prediction:
{prediction}

Placement Probability:
{probability}%

Speak DIRECTLY to the student.

Use "you", "your", and "I recommend".

DO NOT use phrases like:
- "The student..."
- "He/She..."
- "This candidate..."
- "The applicant..."

Be friendly, motivating, and professional, like a personal mentor.

Return ONLY the following headings exactly.

Recommended Career:
Reason:
Skill Gaps:
Learning Roadmap:
Project Ideas:
Recommended Certifications:
Interview Preparation:

Rules:
- Give personalized advice.
- Be encouraging.
- Keep each section concise.
- Use bullet points wherever appropriate.
- Focus on improving employability in today's job market.
- Do not mention that you are an AI.
- Do not add introductions or conclusions.
"""

    response=client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role":"system","content":"You are an expert AI Career Mentor."},
            {"role":"user","content":prompt}
        ],
        temperature=0.7,
        max_tokens=4096,
        reasoning_effort="low",
    )

    return response.choices[0].message.content