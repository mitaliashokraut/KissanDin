import vertexai
from vertexai.generative_models import GenerativeModel

# Correct region (important)
vertexai.init(project="kissandin", location="us-central1")

# Latest working model
model = GenerativeModel("gemini-1.5-flash")


def get_ai_response(user_message):
    prompt = f"""
You are KisanDin AI 🌾

Talk like a helpful Indian farming expert.
Use Hindi + simple English.

Farmer asked:
{user_message}

Give:
- Clear advice
- Practical steps
- Friendly tone
"""

    response = model.generate_content(prompt)

    return response.text
