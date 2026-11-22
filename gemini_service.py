
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)


def generate_sql(prompt):
    try:
        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt
        )

        if response.status != "completed":
            raise RuntimeError(
                f"Gemini request status: {response.status}"
            )

        if not response.output_text:
            raise RuntimeError(
                "Gemini returned an empty response."
            )

        return response.output_text.strip()

    except Exception as error:
        raise RuntimeError(
            f"Gemini API error: {error}"
        ) from error
