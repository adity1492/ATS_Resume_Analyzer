from groq import Groq
from config import GROQ_API_KEY

client = Groq(
    api_key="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"
)

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "user",
            "content": "What is ATS?"
        }
    ]
)

print(
    response.choices[0].message.content
)