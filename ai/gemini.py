import os
from google import genai

client = genai.Client(api_key="AIzaSyBdrGME5f8jvQmpu61uY9YUqXKzzAJ7eII")

def ask_ai(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-lite",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return "🌾 Neem oil spray karo subah. Zinc sulphate 2g/liter. 3 din mein check karo. 🙏"
