import json
import os
import re
from dotenv import load_dotenv
import google.generativeai as genai
from agent.prompts import EXTRACTION_PROMPT

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def safe_json_parse(content: str):
    content = content.replace("```json", "").replace("```", "").strip()
    match = re.search(r"\{.*\}", content, re.DOTALL)
    if not match:
        raise json.JSONDecodeError("No JSON found", content, 0)
    return json.loads(match.group(0))

def analyze_meeting(transcript: str):
    prompt = EXTRACTION_PROMPT + transcript

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.2,
            "max_output_tokens": 4096
        }
    )

    content = response.text.strip()

    try:
        return json.loads(content)
    except:
        return safe_json_parse(content)