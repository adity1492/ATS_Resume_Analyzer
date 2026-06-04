from resume_parser_ai import (
    extract_resume_data
)

sample_resume = """
Aditya Raj

Email:
abc@gmail.com

Phone:
9234940357

Skills:
Python
Java
SQL
"""

result = extract_resume_data(
    sample_resume
)

print(result)