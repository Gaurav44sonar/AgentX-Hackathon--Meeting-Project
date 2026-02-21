import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_followup(owner, task, deadline):
    prompt = f"""
Generate a professional reminder email.

Owner: {owner}
Task: {task}
Deadline: {deadline}

If overdue → urgent tone.
If high priority → firm but respectful.
Otherwise → polite reminder.

Return only the email body.
"""

    response = model.generate_content(prompt)
    return response.text.strip()