import json
from groq import Groq
from config import GROQ_API_KEY

client = Groq(
    api_key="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"
)


def extract_resume_data(
    resume_text
):

    prompt = f"""
Extract resume information.

IMPORTANT RULES:

Return ONLY valid JSON.

Do NOT return:

- Explanation
- Notes
- Markdown
- ```json

All list items MUST be strings.

Example:

{{
    "name": "Aditya Raj",
    "email": "abc@gmail.com",
    "phone": "+91 9999999999",
    "linkedin": "linkedin url",

    "summary": "Professional summary",

    "skills": [
        "Python",
        "Java",
        "Machine Learning"
    ],

    "projects": [
        "Garuda 1.0 - RC Plane"
    ],

    "experience": [
        "Intern - Tata Steel",
        "Volunteer - IIT Patna"
    ],

    "education": [
        "B.Tech CSE - MIT",
        "12th - Kishan College"
    ],

    "certifications": [
        "AI Internship - NIELIT"
    ]
}}

Resume:

{resume_text}
"""

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        result = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )

        return result

    except Exception as e:

        print(
            f"Resume Parser Error: {e}"
        )

        return "{}"