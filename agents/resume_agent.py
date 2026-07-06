from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def improve_resume(text):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
Improve this resume.

{text}

Return:
- Better wording
- Professional format
- Suggestions
"""
    )
    return response.text