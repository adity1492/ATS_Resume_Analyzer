from groq import Groq
from config import GROQ_API_KEY

client = Groq(
    api_key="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"
)


def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    Return:
    1. Skills
    2. Strengths
    3. Weaknesses
    4. ATS Issues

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

        return response.choices[0].message.content

    except Exception as e:

        return f"Groq API Error: {str(e)}"


def compare_resume_jd(
    resume_text,
    job_description
):

    prompt = f"""
    Compare this resume with the job description.

    Give:

    ATS Score (out of 100)

    Matching Skills

    Missing Skills

    Recommendations

    Resume:
    {resume_text}

    Job Description:
    {job_description}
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

        return response.choices[0].message.content

    except Exception as e:

        return f"Groq API Error: {str(e)}"


def generate_optimized_resume(
    resume_text,
    job_description
):

    prompt = f"""
    You are a professional resume writer.

    Return resume information in this exact format:

    NAME:
    ...

    EMAIL:
    ...

    PHONE:
    ...

    LINKEDIN:
    ...

    SUMMARY:
    ...

    SKILLS:
    ...

    PROJECTS:
    ...

    EXPERIENCE:
    ...

    EDUCATION:
    ...

    CERTIFICATIONS:
    ...

    Resume:
    {resume_text}

    Job Description:
    {job_description}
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

        return response.choices[0].message.content

    except Exception as e:

        return f"Groq API Error: {str(e)}"