from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def make_plan(goal):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
Create a study plan for:

{goal}

Make it:
- Daily
- Easy to follow
- Motivating
"""
    )
    return response.text