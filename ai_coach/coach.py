
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from ai_coach.prompts import SYSTEM_PROMPT, build_coach_prompt


# Load API key from the .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Check your .env file."
    )


# Create Gemini client
client = genai.Client(api_key=API_KEY)


def generate_match_explanation(metrics):

    """
    Generate a beginner-friendly match explanation
    using verified metrics from the Match Intelligence Engine.
    """

    user_prompt = build_coach_prompt(metrics)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.3
            )
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        print("Gemini API error:", error)
        return (
            "Sorry, MatchIQ could not generate an explanation "
            "right now. Please try again."
        )
