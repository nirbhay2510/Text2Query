import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Testing Gemini Flash Lite...")

try:
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Reply with exactly one word: SUCCESS"
    )

    print("Status:", response.status)
    print("Response:", response.output_text)

except Exception as e:
    print("ERROR:", type(e).__name__)
    print(str(e))