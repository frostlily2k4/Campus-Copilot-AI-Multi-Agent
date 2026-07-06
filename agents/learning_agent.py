from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def explain_topic(topic):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
You are an AI tutor.

Explain the following topic in a simple way:

{topic}

Include:
- Definition
- Key concepts
- Example
- Summary
"""
    )
    return response.text